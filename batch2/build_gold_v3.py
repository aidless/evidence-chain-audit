#!/usr/bin/env python3
"""Build claims_batch2_v3.jsonl = v2 (121, untouched) + gold/part_v3.py (5)."""
from __future__ import annotations
import hashlib, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "claims_batch2_v2.jsonl")
OUT = os.path.join(HERE, "claims_batch2_v3.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch2_v3")


def main():
    tweets = [json.loads(l) for l in open(os.path.join(HERE, "tweets.jsonl"), encoding="utf-8") if l.strip()]
    no = {t["id"]: i + 1 for i, t in enumerate(tweets)}
    author = {t["id"]: t.get("screen") for t in tweets}
    base = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    spec = importlib.util.spec_from_file_location("part_v3", os.path.join(HERE, "gold", "part_v3.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out = list(base); n = len(base)
    for c in m.CLAIMS:
        tid = c["tweet_id"]
        if tid not in no:
            sys.exit(f"unknown tweet_id {tid}")
        n += 1
        out.append({"id": f"G{n:03d}", "tweet_no": no[tid], "theme": "batch2", "author": author[tid],
                    "tweet_id": tid, "claim": c["claim"], "claim_type": c["claim_type"],
                    "verdict": c["verdict"], "amplification": c.get("amplification", []),
                    "conditions": c.get("conditions", []), "evidence": c.get("evidence", []),
                    "gold_note": c["gold_note"], "src": f"batch2/evidence_deep/{tid}.json",
                    "added_in": "v3"})
    for r in out:
        r.setdefault("added_in", "v1")
    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch2_v3.jsonl\n")
    from collections import Counter
    print(f"wrote {len(out)} claims (v2 {len(base)} + v3 {len(m.CLAIMS)}) sha256 {h}")
    print("verdict", dict(Counter(r["verdict"] for r in out)))
    print("supported share", round(sum(1 for r in out if r["verdict"] == "supported") / len(out), 3))


if __name__ == "__main__":
    main()
