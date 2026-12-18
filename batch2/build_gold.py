#!/usr/bin/env python3
"""Build batch2/claims_batch2.jsonl from gold/part{1,2,3}.py and tweets.jsonl."""
from __future__ import annotations
import hashlib, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER_FILE = os.path.join(HERE, "tweets.jsonl")
OUT = os.path.join(HERE, "claims_batch2.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch2")


def load_part(name):
    p = os.path.join(HERE, "gold", name)
    spec = importlib.util.spec_from_file_location(name[:-3], p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CLAIMS


def main():
    tweets = [json.loads(l) for l in open(ORDER_FILE, encoding="utf-8") if l.strip()]
    order = [t["id"] for t in tweets]
    no = {tid: i + 1 for i, tid in enumerate(order)}
    author = {t["id"]: t.get("screen") for t in tweets}
    allc = load_part("part1.py") + load_part("part2.py") + load_part("part3.py")
    by_tid = {tid: [] for tid in order}
    for c in allc:
        if c["tweet_id"] not in by_tid:
            sys.exit(f"unknown tweet_id {c['tweet_id']}")
        by_tid[c["tweet_id"]].append(c)
    missing = [t for t in order if not by_tid[t]]
    if missing:
        sys.exit(f"tweets without claims: {missing}")

    out = []
    k = 0
    for tid in order:
        for c in by_tid[tid]:
            k += 1
            r = {
                "id": f"G{k:03d}",
                "tweet_no": no[tid],
                "theme": "batch2",
                "author": author[tid],
                "tweet_id": tid,
                "claim": c["claim"],
                "claim_type": c["claim_type"],
                "verdict": c["verdict"],
                "amplification": c.get("amplification", []),
                "conditions": c.get("conditions", []),
                "evidence": c.get("evidence", []),
                "gold_note": c["gold_note"],
                "src": f"batch2/evidence_deep/{tid}.json",
            }
            out.append(r)
    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{h}  claims_batch2.jsonl\n")
    print(f"wrote {len(out)} claims / {len(order)} tweets -> {OUT}")
    print("sha256", h)
    from collections import Counter
    print("verdict", dict(Counter(r["verdict"] for r in out)))
    print("claims_per_tweet", dict(Counter(r["tweet_no"] for r in out)))
    print("amplification", dict(Counter(a for r in out for a in r["amplification"])))


if __name__ == "__main__":
    main()
