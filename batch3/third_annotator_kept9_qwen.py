#!/usr/bin/env python3
"""Third annotator (different model family) for the 9 kept disagreements in
batch3 v2.1. Reads evidence_deep page texts (truncated) + claim + tweet text,
calls a Kimi model via the local gateway, writes third_annotator_kept9_qwen.jsonl
and THIRD_ANNOTATOR_KEPT9.md."""
from __future__ import annotations
import json, os, re, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KEEP = ["B3010", "B3012", "B3031", "B3069", "B3071", "B3104", "B3105", "B3116", "B3129"]
MODEL = "modelscope/Qwen/Qwen4-35B-A3B"
BASE = "http://127.0.0.1:3425/v1"
VERDICTS = ["supported", "qualified", "unsupported", "unverifiable"]
AMPS = ["condition_omission", "protocol_mismatch", "attribution_mismatch",
        "temporal_misrepresentation", "absolute_overclaim", "base_rate_neglect",
        "evidence_substitution", "definition_stretch", "feasibility_omission",
        "anecdote_generalization", "unsourced"]

SYSTEM = """你是独立的主张审计标注者（第三标注者）。只依据给定证据，对一条社媒子主张判断成立程度。
verdict 四选一：
- supported：按原样成立（一手证据支持，且没有会改变结论的关键遗漏）
- qualified：核心事实为真，但遗漏了重要条件/口径/协议/时间/范围，按原样读会误导
- unsupported：关键事实错误，或结论超出其自身证据
- unverifiable：没有一手来源、查无实据、无法证实
（口径提示：观点/主观评价/预测→unverifiable；无出处断言→unverifiable；只有事实错误/结论超出证据→unsupported；
 核实者的未知或方法细节不等于被省略条件，若省略的条件不改变主张真值→supported。）
只输出一个 JSON 对象，字段：verdict, amplification（数组，只能取给定的放大类型，可空）, omitted_conditions（中文短句数组，verdict 非 supported 时至少一条）, evidence_urls（你依据的 URL，只能来自给定证据）, reason（1-2 句中文）, confidence（0-1）。"""


def build_prompt(c, ev, limit=6000):
    parts = [f"【推文原文】\n{c['_tweet_text']}", f"【待判定的子主张】\n{c['claim']}",
             "【证据页正文（截断）】"]
    for p in ev.get("pages", []):
        t = p.get("deep_text") or p.get("text") or ""
        if t:
            parts.append(f"[URL: {p['url']}]\n{t[:limit]}")
    parts.append("请按 system 要求只输出 JSON。")
    return "\n\n".join(parts)


def call(model, prompt, timeout=300, max_tokens=2500):
    body = json.dumps({"model": model, "messages": [{"role": "system", "content": SYSTEM},
                                                     {"role": "user", "content": prompt}],
                       "max_tokens": max_tokens}).encode()
    req = urllib.request.Request(BASE + "/chat/completions", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def parse_json(text):
    if not text:
        return None
    text = text.strip()
    text = re.sub(r"^```(?:json)?|```$", "", text, flags=re.M).strip()
    for m in re.finditer(r"\{", text):
        try:
            o = json.loads(text[m.start():])
            if isinstance(o, dict) and "verdict" in o:
                return o
        except Exception:
            continue
    return None


def main():
    claims = {r["id"]: r for r in (json.loads(l) for l in open(os.path.join(HERE, "claims_batch3_v2_1.jsonl"), encoding="utf-8") if l.strip())}
    tweets = [json.loads(l) for l in open(os.path.join(HERE, "tweets.jsonl"), encoding="utf-8") if l.strip()]
    blind = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(HERE, "blind_annotation_b_full.jsonl"), encoding="utf-8") if l.strip()}
    out = []
    for i in KEEP:
        c = dict(claims[i]); tw = tweets[c["tweet_no"] - 1]
        c["_tweet_text"] = tw["text"]
        evf = os.path.join(HERE, "evidence_deep", str(c["tweet_id"]) + ".json")
        ev = json.load(open(evf, encoding="utf-8"))
        prompt = build_prompt(c, ev)
        res, o, err = None, None, None
        for attempt in range(3):
            try:
                res = call(MODEL, prompt)
                o = parse_json(res["choices"][0]["message"].get("content") or "")
                if o: break
            except Exception as e:
                err = str(e)[:300]; time.sleep(5 + 5 * attempt)
        if not o:
            print("FAIL", i, err); out.append({"id": i, "error": err}); continue
        rec = {"id": i, "model": MODEL,
               "verdict": o.get("verdict"), "amplification": o.get("amplification") or [],
               "omitted_conditions": o.get("omitted_conditions") or [],
               "evidence_urls": o.get("evidence_urls") or [], "reason": o.get("reason", ""),
               "confidence": o.get("confidence")}
        out.append(rec)
        print(i, rec["verdict"], "| gold", c["verdict"], "| blind", blind[i]["verdict"], flush=True)
    with open(os.path.join(HERE, "third_annotator_kept9_qwen.jsonl"), "w", encoding="utf-8") as f:
        for r in out: f.write(json.dumps(r, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
