#!/usr/bin/env python3
"""Build claims_batch2_v2.jsonl = v1 claims (G001-G106, untouched) + gold/part_v2.py additions."""
from __future__ import annotations
import hashlib, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
V1 = os.path.join(HERE, "claims_batch2.jsonl")
OUT = os.path.join(HERE, "claims_batch2_v2.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch2_v2")


def main():
    tweets = [json.loads(l) for l in open(os.path.join(HERE, "tweets.jsonl"), encoding="utf-8") if l.strip()]
    no = {t["id"]: i + 1 for i, t in enumerate(tweets)}
    author = {t["id"]: t.get("screen") for t in tweets}
    base = [json.loads(l) for l in open(V1, encoding="utf-8") if l.strip()]
    spec = importlib.util.spec_from_file_location("part_v2", os.path.join(HERE, "gold", "part_v2.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    claims = m.CLAIMS
    out = list(base)
    n = len(base)
    for c in claims:
        tid = c["tweet_id"]
        if tid not in no:
            sys.exit(f"unknown tweet_id {tid}")
        n += 1
        out.append({
            "id": f"G{n:03d}", "tweet_no": no[tid], "theme": "batch2", "author": author[tid],
            "tweet_id": tid, "claim": c["claim"], "claim_type": c["claim_type"],
            "verdict": c["verdict"], "amplification": c.get("amplification", []),
            "conditions": c.get("conditions", []), "evidence": c.get("evidence", []),
            "gold_note": c["gold_note"], "src": f"batch2/evidence_deep/{tid}.json",
            "added_in": "v2",
        })
    for r in out:
        r.setdefault("added_in", "v1")
    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch2_v2.jsonl\n")
    print(f"wrote {len(out)} claims (v1 {len(base)} + v2 {len(claims)}) -> {OUT}")
    print("sha256", h)
    from collections import Counter
    print("verdict", dict(Counter(r["verdict"] for r in out)))
    print("added verdicts", dict(Counter(r["verdict"] for r in out if r["added_in"] == "v2")))
    print("supported share", f"{sum(1 for r in out if r['verdict']=='supported')/len(out):.3f}")


if __name__ == "__main__":
    main()
