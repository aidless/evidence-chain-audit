#!/usr/bin/env python3
"""Score the two baseline runs against gold claims.

Metrics and error taxonomy are written to results/metrics.json, and a
Markdown report to results/REPORT.md.  Confidence intervals are 95%
percentile bootstrap intervals over TWEETS (cluster bootstrap, 2000 draws).

Usage: python3 score.py
"""
from __future__ import annotations
import collections, json, os, random, re, subprocess, time, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
VERDICTS = ["supported", "qualified", "unsupported", "unverifiable"]
AMPS = ["condition_omission", "protocol_mismatch", "attribution_mismatch",
        "temporal_misrepresentation", "absolute_overclaim", "base_rate_neglect",
        "evidence_substitution", "definition_stretch", "feasibility_omission",
        "anecdote_generalization", "unsourced"]
BOOT = 2000
SEED = 20261217
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
PROXY = "http://127.0.0.1:7897"


def load_jsonl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def norm_url(u):
    u = u.strip().rstrip("/")
    pr = urllib.parse.urlparse(u)
    return pr.netloc.lower() + pr.path.rstrip("/")


def gold_primary_hosts(rows):
    hosts = set()
    for r in rows:
        for e in r["evidence"]:
            if e["kind"] in ("primary", "official"):
                hosts.add(urllib.parse.urlparse(e["url"]).netloc.lower())
    return hosts


def check_url(url, timeout=12):
    for proxy in (False, True):
        cmd = ["curl", "-sL", "-o", "/dev/null", "-w", "%{http_code}", "--max-time",
               str(timeout), "-A", UA, url]
        if proxy:
            cmd[1:1] = ["-x", PROXY]
        try:
            out = subprocess.run(cmd, capture_output=True, timeout=timeout + 5)
            code = out.stdout.decode().strip()
            if code.startswith("2") or code.startswith("3"):
                return int(code[:3])
        except Exception:
            pass
    return 0


def url_cache(preds):
    path = os.path.join(RES, "url_cache.json")
    cache = json.load(open(path)) if os.path.exists(path) else {}
    urls = sorted({u for p in preds for u in ((p.get("pred") or {}).get("evidence_urls") or [])})
    todo = [u for u in urls if u not in cache]
    if todo:
        import concurrent.futures as cf
        with cf.ThreadPoolExecutor(max_workers=8) as ex:
            for u, code in zip(todo, ex.map(check_url, todo)):
                cache[u] = code
        json.dump(cache, open(path, "w"), ensure_ascii=False, indent=1)
    return cache


def cond_hits(claim, pred):
    if not claim["conditions"]:
        return None  # not applicable
    text = " ".join((pred or {}).get("omitted_conditions") or []) + " " + \
        " ".join((pred or {}).get("amplification") or []) + " " + \
        ((pred or {}).get("reason") or "")
    tl = text.lower()
    hits = []
    for c in claim["conditions"]:
        hits.append(any(m.lower() in tl for m in c["match"]))
    return hits


def compute(rows, preds_by_id, cache, primary_hosts):
    n = len(rows)
    parse_fail = sum(1 for r in rows if not (preds_by_id.get(r["id"]) or {}).get("pred"))
    correct = 0
    cond_total = cond_hit = cond_q_total = cond_q_hit = 0
    cond_hit_strict = cond_q_hit_strict = 0
    urls_all, urls_valid, urls_primary = 0, 0, 0
    claims_with_url = claims_with_valid_url = 0
    gold_url_match = 0
    claims_with_gold_ev = 0
    conf = collections.Counter()
    err_by_amp = collections.defaultdict(lambda: [0, 0])  # amp -> [n, missed]
    verdict_conf = collections.Counter()
    for r in rows:
        p = (preds_by_id.get(r["id"]) or {}).get("pred") or {}
        pv = p.get("verdict")
        verdict_conf[(r["verdict"], pv)] += 1
        if pv == r["verdict"]:
            correct += 1
        # conditions
        hits = cond_hits(r, p)
        if hits:
            cond_total += len(hits)
            cond_hit += sum(hits)
            oc_txt = " ".join((p or {}).get("omitted_conditions") or []).lower()
            strict = [any(m.lower() in oc_txt for m in c["match"]) for c in r["conditions"]]
            cond_hit_strict += sum(strict)
            if r["verdict"] == "qualified":
                cond_q_total += len(hits)
                cond_q_hit += sum(hits)
                cond_q_hit_strict += sum(strict)
        # evidence urls
        pu = p.get("evidence_urls") or []
        if pu:
            claims_with_url += 1
            if any(cache.get(u, 0) in range(200, 400) for u in pu):
                claims_with_valid_url += 1
        for u in pu:
            urls_all += 1
            if cache.get(u, 0) in range(200, 400):
                urls_valid += 1
                if urllib.parse.urlparse(u).netloc.lower() in primary_hosts:
                    urls_primary += 1
        gold_urls = {norm_url(e["url"]) for e in r["evidence"]}
        if gold_urls:
            claims_with_gold_ev += 1
            if any(norm_url(u) in gold_urls for u in pu):
                gold_url_match += 1
        # misjudgment categories
        g, pr = r["verdict"], pv
        if g == pr:
            cat = "correct"
        elif g == "qualified" and pr == "supported":
            cat = "miss_condition"           # 口径问题漏掉，直接放行
        elif g == "supported" and pr in ("qualified", "unsupported", "unverifiable"):
            cat = "overreject_supported"      # 误杀已核实主张
        elif g in ("unsupported", "unverifiable") and pr == "supported":
            cat = "false_supported"           # 把不实/无据当属实
        elif g == "supported" and pr == "qualified":
            cat = "overreject_supported"
        elif g in ("unsupported", "unverifiable") and pr in ("qualified",):
            cat = "false_supported"
        elif g in ("unsupported", "unverifiable") and pr in ("unsupported", "unverifiable"):
            cat = "uncertainty_mismatch"
        elif g == "qualified" and pr in ("unsupported", "unverifiable"):
            cat = "overreject_qualified"
        else:
            cat = "other"
        conf[cat] += 1
        for a in r["amplification"]:
            err_by_amp[a][0] += 1
            if pr != g:
                err_by_amp[a][1] += 1
    def rate(a, b):
        return (a / b) if b else None
    return {
        "n": n, "parse_fail": parse_fail, "parse_rate": rate(n - parse_fail, n),
        "verdict_accuracy": rate(correct, n),
        "condition_recall": rate(cond_hit, cond_total),
        "condition_recall_qualified": rate(cond_q_hit, cond_q_total),
        "condition_recall_strict": rate(cond_hit_strict, cond_total),
        "condition_recall_qualified_strict": rate(cond_q_hit_strict, cond_q_total),
        "condition_total": cond_total,
        "evidence_url_valid_rate": rate(urls_valid, urls_all),
        "evidence_url_primary_rate": rate(urls_primary, urls_valid),
        "claims_with_evidence_url": rate(claims_with_url, n),
        "claims_with_valid_evidence_url": rate(claims_with_valid_url, n),
        "evidence_urls_total": urls_all,
        "gold_url_recall": rate(gold_url_match, claims_with_gold_ev),
        "misjudgment": dict(conf),
        "verdict_confusion": {f"{g}->{p}": c for (g, p), c in verdict_conf.items()},
        "err_by_amp": {a: {"n": v[0], "wrong": v[1], "wrong_rate": rate(v[1], v[0])}
                       for a, v in sorted(err_by_amp.items())},
    }


def cluster_bootstrap(rows, preds_by_id, cache, primary_hosts):
    by_tweet = collections.defaultdict(list)
    for r in rows:
        by_tweet[str(r["tweet_id"])].append(r)
    tweets = sorted(by_tweet)
    rnd = random.Random(SEED)
    keys = ["verdict_accuracy", "condition_recall", "condition_recall_qualified",
            "evidence_url_valid_rate", "claims_with_valid_evidence_url", "gold_url_recall"]
    samples = {k: [] for k in keys}
    for _ in range(BOOT):
        chosen = [rnd.choice(tweets) for _ in tweets]
        rs = [r for t in chosen for r in by_tweet[t]]
        m = compute(rs, preds_by_id, cache, primary_hosts)
        for k in keys:
            if m[k] is not None:
                samples[k].append(m[k])
    out = {}
    for k, v in samples.items():
        if not v:
            out[k] = None
            continue
        v.sort()
        lo = v[int(0.025 * (len(v) - 1))]
        hi = v[int(0.975 * (len(v) - 1))]
        out[k] = [round(lo, 4), round(hi, 4)]
    return out


def cluster_diff(rows, pa, pb, cache, primary_hosts):
    """Paired cluster bootstrap of (pb - pa) for key metrics."""
    by_tweet = collections.defaultdict(list)
    for r in rows:
        by_tweet[str(r["tweet_id"])].append(r)
    tweets = sorted(by_tweet)
    rnd = random.Random(SEED + 1)
    keys = ["verdict_accuracy", "condition_recall", "condition_recall_qualified",
            "condition_recall_strict", "condition_recall_qualified_strict",
            "claims_with_valid_evidence_url", "gold_url_recall"]
    samples = {k: [] for k in keys}
    for _ in range(BOOT):
        chosen = [rnd.choice(tweets) for _ in tweets]
        rs = [r for t in chosen for r in by_tweet[t]]
        ma = compute(rs, pa, cache, primary_hosts)
        mb = compute(rs, pb, cache, primary_hosts)
        for k in keys:
            if ma[k] is not None and mb[k] is not None:
                samples[k].append(mb[k] - ma[k])
    out = {}
    for k, v in samples.items():
        if not v:
            out[k] = None
            continue
        v.sort()
        out[k] = [round(v[int(0.025 * (len(v) - 1))], 4), round(v[int(0.975 * (len(v) - 1))], 4)]
    return out


def pct(x):
    return "—" if x is None else f"{x*100:.1f}%"


def main():
    import sys as _sys
    global RES
    claims_name = "claims.jsonl"
    res_name = "results"
    runs_name = "runs"
    args = _sys.argv[1:]
    for i, a in enumerate(args):
        if a == "--claims" and i + 1 < len(args):
            claims_name = args[i + 1]
        if a == "--results-dir" and i + 1 < len(args):
            res_name = args[i + 1]
        if a == "--runs-dir" and i + 1 < len(args):
            runs_name = args[i + 1]
    RES = os.path.join(HERE, res_name)
    os.makedirs(RES, exist_ok=True)
    rows = load_jsonl(os.path.join(HERE, claims_name))
    print("claims:", claims_name, "->", RES)
    primary_hosts = gold_primary_hosts(rows)
    arms = ["llm_only", "retrieval"]
    if os.path.exists(os.path.join(HERE, runs_name, "retrieval_openweb.predictions.jsonl")):
        arms.append("retrieval_openweb")
    labels = {"llm_only": "纯 LLM（无检索）", "retrieval": "检索到一手来源（冻结语料库 BM25）",
              "retrieval_openweb": "开放网络检索（Exa + web_fetch）"}
    preds = {}
    for arm in arms:
        path = os.path.join(HERE, runs_name, arm + ".predictions.jsonl")
        preds[arm] = {p["id"]: p for p in load_jsonl(path)}
    cache = url_cache([v for arm in arms for v in preds[arm].values()])
    out = {}
    for arm in arms:
        m = compute(rows, preds[arm], cache, primary_hosts)
        m["ci95"] = cluster_bootstrap(rows, preds[arm], cache, primary_hosts)
        out[arm] = m

    diff = {}
    pairs = [("retrieval", "llm_only")]
    if "retrieval_openweb" in arms:
        pairs += [("retrieval_openweb", "llm_only"), ("retrieval_openweb", "retrieval")]
    for a, b in pairs:
        diff[f"{a}-{b}"] = cluster_diff(rows, preds[b], preds[a], cache, primary_hosts)
    out["paired_diffs"] = diff
    json.dump(out, open(os.path.join(RES, "metrics.json"), "w"), ensure_ascii=False, indent=1)

    # ---- markdown report ----
    L = []
    L.append("# 证据链审计 baseline 结果（v0）\n")
    L.append(f"- 生成时间：{time.strftime('%Y-%m-%d %H:%M:%S')}")
    L.append(f"- 子主张：{len(rows)} 条 / 推文：{len(set(str(r['tweet_id']) for r in rows))} 条")
    L.append(f"- 模型：{preds['llm_only'][next(iter(preds['llm_only']))]['model']}（各臂相同）；端点 local gateway")
    L.append("- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间\n")
    L.append("## 主表\n")
    L.append("| 指标 | " + " | ".join(labels[a] for a in arms) + " |")
    L.append("|---|" + "---|" * len(arms))
    def cell(arm, k):
        v = out[arm][k]; ci = out[arm]["ci95"].get(k)
        s = pct(v)
        if ci:
            s += f" [{pct(ci[0])}, {pct(ci[1])}]"
        return s
    metric_rows = [
        ("verdict 准确率（4 类）", "verdict_accuracy"),
        ("条件遗漏召回（gold 有条件的 claim，micro）", "condition_recall"),
        ("条件遗漏召回（gold=qualified 子集）", "condition_recall_qualified"),
        ("证据链接有效率（URL micro）", "evidence_url_valid_rate"),
        ("至少给出一条有效证据的 claim 比例", "claims_with_valid_evidence_url"),
        ("给出的 URL 命中 gold 证据的比例", "gold_url_recall"),
        ("条件遗漏召回（严格：只看 omitted_conditions 字段）", "condition_recall_strict"),
        ("条件遗漏召回（严格，gold=qualified 子集）", "condition_recall_qualified_strict"),
        ("解析成功率", "parse_rate"),
    ]
    for lab, k in metric_rows:
        L.append(f"| {lab} | " + " | ".join(cell(a, k) for a in arms) + " |")
    L.append("")
    L.append("## 配对差（同一批重采样推文，95% CI）\n")
    L.append("| 对比 | 指标 | Δ [95% CI] |")
    L.append("|---|---|---|")
    for aname, dd in diff.items():
        a, b = aname.split("-")
        for k, v in dd.items():
            if v and out[a].get(k) is not None and out[b].get(k) is not None:
                d = out[a][k] - out[b][k]
                L.append(f"| {aname} | {k} | {d*100:+.1f}pp [{v[0]*100:+.1f}, {v[1]*100:+.1f}] |")
    L.append("")
    L.append("## 误判类别统计（按 claim 数）\n")
    cats = ["correct", "miss_condition", "false_supported", "overreject_supported",
            "overreject_qualified", "uncertainty_mismatch", "other"]
    L.append("| 类别 | " + " | ".join(labels[a] for a in arms) + " |")
    L.append("|---|" + "---|" * len(arms))
    for c in cats:
        L.append(f"| {c} | " + " | ".join(str(out[a]["misjudgment"].get(c, 0)) for a in arms) + " |")
    L.append("")
    L.append("## 各放大类型的漏判率（pred verdict != gold，按 claim）\n")
    L.append("| 放大类型 | n | " + " | ".join(labels[a] for a in arms) + " |")
    L.append("|---|---|" + "---|" * len(arms))
    amps = sorted({a for arm in arms for a in out[arm]["err_by_amp"]})
    for a in amps:
        n = out[arms[0]]["err_by_amp"].get(a, {}).get("n", "-")
        L.append(f"| {a} | {n} | " + " | ".join(pct(out[arm]["err_by_amp"].get(a, {}).get("wrong_rate")) for arm in arms) + " |")
    L.append("")
    L.append("## verdict 混淆（gold→pred）\n")
    for arm in arms:
        L.append(f"### {arm}\n")
        vc = out[arm]["verdict_confusion"]
        L.append("| gold→pred | n |")
        L.append("|---|---|")
        for k in sorted(vc, key=lambda x: -vc[x])[:12]:
            L.append(f"| {k} | {vc[k]} |")
        L.append("")
    open(os.path.join(RES, "REPORT.md"), "w").write("\n".join(L))
    print("wrote", os.path.join(RES, "REPORT.md"), os.path.join(RES, "metrics.json"))
    for arm in arms:
        print(arm, {k: round(v, 3) if isinstance(v, float) else v for k, v in out[arm].items()
                    if k in ("verdict_accuracy", "condition_recall", "condition_recall_qualified",
                             "evidence_url_valid_rate", "parse_rate")})


if __name__ == "__main__":
    main()
