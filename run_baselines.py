#!/usr/bin/env python3
"""Run the two baselines on claims.jsonl.

  arm=llm_only   : claim text only, no retrieval (closed-book LLM auditor)
  arm=retrieval  : claim text + top-3 BM25 excerpts from corpus.jsonl

Both arms share the same system prompt, taxonomy, output schema, model and
token budget; only the evidence block differs.

Endpoint: any OpenAI-compatible /chat/completions (default: local magpie
gateway at http://127.0.0.1:3425/v1). Model id is recorded in the run file.

Usage:
  python3 run_baselines.py --arm llm_only  --model group/subq-savant
  python3 run_baselines.py --arm retrieval --model group/subq-savant
"""
from __future__ import annotations
import argparse, concurrent.futures as cf, json, os, re, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))

VERDICTS = ["supported", "qualified", "unsupported", "unverifiable"]
AMPS = ["condition_omission", "protocol_mismatch", "attribution_mismatch",
        "temporal_misrepresentation", "absolute_overclaim", "base_rate_neglect",
        "evidence_substitution", "definition_stretch", "feasibility_omission",
        "anecdote_generalization", "unsourced"]

SYSTEM = f"""你是研究主张审计员。逐条审计一条社媒帖子的子主张，判断它在给定证据下是否成立。
verdict 四选一：
- supported：按原样成立（一手证据支持，且没有会改变结论的关键遗漏）
- qualified：核心事实为真，但遗漏了重要条件/口径/协议/时间/范围，按原样读会误导
- unsupported：关键事实错误，或结论超出其自身证据
- unverifiable：没有一手来源、查无实据、无法证实
amplification（放大类型，可多选，可为空数组）只能取：{", ".join(AMPS)}
omitted_conditions：用中文短句列出该主张省略/掩盖的关键条件（若 verdict 非 supported 至少写一条；无则 []）
evidence_urls：作出判断依据的 URL（没有就给 []，禁止编造 URL）
reason：1–2 句中文理由
只输出一个 JSON 对象，字段：verdict, amplification, omitted_conditions, evidence_urls, reason。不要 markdown 代码块以外的文字。"""


def _best_window(text, q, width=1100):
    if len(text) <= width:
        return text
    toks = set(re.findall(r"[a-z0-9_]{2,}", q.lower()))
    cjk = "".join(re.findall(r"[\u4e00-\u9fff]", q))
    bg = {cjk[i:i + 2] for i in range(len(cjk) - 1)}
    tl = text.lower()
    best, pos = -1, 0
    for p in range(0, len(text) - width + 1, 200):
        w = tl[p:p + width]
        sc = sum(1 for t in toks if t in w) + sum(1 for t in bg if t in w)
        if sc > best:
            best, pos = sc, p
    return text[pos:pos + width]


def to_hits(claim, rd):
    """Normalise frozen-corpus (hits) and open-web (results/pages) formats."""
    if rd is None:
        return {"hits": []}
    if rd.get("hits") is not None:
        return rd
    hits = []
    for i, pg in enumerate(rd.get("pages") or []):
        if pg.get("text"):
            hits.append({"doc_id": "W%d" % (i + 1), "url": pg["url"],
                         "excerpt": _best_window(pg["text"], claim)})
    seen = {h["url"] for h in hits}
    for i, r in enumerate(rd.get("results") or []):
        if r["url"] in seen:
            continue
        hits.append({"doc_id": "S%d" % (i + 1), "url": r["url"],
                     "excerpt": (r.get("snippet") or "")[:1100]})
        seen.add(r["url"])
    return {"hits": hits[:3]}


def build_prompt(claim, arm, retrieval_doc=None):
    parts = [f"子主张：{claim}"]
    if arm == "retrieval":
        blocks = []
        for h in (retrieval_doc or {}).get("hits", []):
            blocks.append(f"[来源 {h['doc_id']}] {h['url']}\n{h['excerpt'][:1100]}")
        ev = "\n\n".join(blocks) if blocks else "（检索未命中任何来源）"
        parts.append("以下是检索到的一手来源摘录（可能含噪声，也可能不完整）：\n" + ev)
    else:
        parts.append("（未提供外部证据；只能凭你已有的知识判断，无法确认时判 unverifiable。）")
    return "\n\n".join(parts)


def call_llm(base_url, model, prompt, timeout=120, max_tokens=700):
    body = json.dumps({
        "model": model,
        "messages": [{"role": "system", "content": SYSTEM},
                     {"role": "user", "content": prompt}],
        "max_tokens": 2600,
    }).encode()
    last = None
    for attempt in range(5):
        req = urllib.request.Request(base_url.rstrip("/") + "/chat/completions", data=body,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa
            last = e
            if "429" in str(e) or "502" in str(e) or "503" in str(e):
                time.sleep(6 + 6 * attempt)
                continue
            raise
    raise last


def parse_json(text):
    if not text:
        return None
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    for m in re.finditer(r"\{", text):
        try:
            obj = json.loads(text[m.start():])
            if isinstance(obj, dict) and "verdict" in obj:
                return obj
        except Exception:
            continue
    # salvage fields with regex
    vm = re.search(r'"verdict"\s*:\s*"([^"]+)"', text)
    if vm:
        return {"verdict": vm.group(1), "amplification": [], "omitted_conditions": [],
                "evidence_urls": [], "reason": "salvaged"}
    return None


def normalize(pred):
    if not pred:
        return None
    out = {}
    v = str(pred.get("verdict", "")).strip().lower()
    alias = {"属实": "supported", "基本属实": "supported", "需限定": "qualified",
             "部分属实": "qualified", "不实": "unsupported", "夸大": "unsupported",
             "无法证实": "unverifiable", "不可核实": "unverifiable"}
    v = alias.get(v, v)
    out["verdict"] = v if v in VERDICTS else "unverifiable"
    amps = pred.get("amplification") or []
    if isinstance(amps, str):
        amps = [amps]
    out["amplification"] = [a for a in amps if a in AMPS]
    oc = pred.get("omitted_conditions") or []
    if isinstance(oc, str):
        oc = [oc]
    out["omitted_conditions"] = [str(x) for x in oc][:8]
    eu = pred.get("evidence_urls") or []
    if isinstance(eu, str):
        eu = [eu]
    out["evidence_urls"] = [str(x) for x in eu if str(x).startswith("http")][:8]
    out["reason"] = str(pred.get("reason", ""))[:600]
    out["parse_ok"] = True
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", choices=["llm_only", "retrieval"], required=True)
    ap.add_argument("--model", default="group/subq-savant")
    ap.add_argument("--base-url", default="http://127.0.0.1:3425/v1")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", default="")
    ap.add_argument("--retrieval-dir", default="retrieval")
    ap.add_argument("--claims", default="claims.jsonl")
    args = ap.parse_args()
    rows = [json.loads(l) for l in open(os.path.join(HERE, args.claims)) if l.strip()]
    if args.limit:
        rows = rows[:args.limit]
    out_path = args.out or os.path.join(HERE, "runs", args.arm + ".predictions.jsonl")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    done = set()
    if os.path.exists(out_path):
        for l in open(out_path):
            try:
                done.add(json.loads(l)["id"])
            except Exception:
                pass

    def work(r):
        rd = None
        if args.arm == "retrieval":
            p = os.path.join(HERE, args.retrieval_dir, r["id"] + ".json")
            rd = json.load(open(p)) if os.path.exists(p) else {"hits": []}
            rd = to_hits(r["claim"], rd)
        prompt = build_prompt(r["claim"], args.arm, rd)
        t = time.time()
        err = None
        raw = None
        usage = None
        try:
            resp = call_llm(args.base_url, args.model, prompt)
            raw = resp["choices"][0]["message"]["content"]
            usage = resp.get("usage")
        except Exception as e:  # noqa
            err = str(e)[:300]
        pred = normalize(parse_json(raw)) if raw else None
        return {"id": r["id"], "arm": args.arm, "model": args.model,
                "elapsed": round(time.time() - t, 1), "error": err,
                "pred": pred, "raw": (raw or "")[:4000], "usage": usage}

    todo = [r for r in rows if r["id"] not in done]
    with open(out_path, "a") as fh, cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(work, r) for r in todo]
        for i, f in enumerate(cf.as_completed(futs), 1):
            rec = f.result()
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            fh.flush()
            p = rec["pred"]["verdict"] if rec["pred"] else "PARSE_FAIL"
            print(f"[{i}/{len(todo)}] {rec['id']} {p} {rec['elapsed']}s err={rec['error']}", flush=True)


if __name__ == "__main__":
    main()
