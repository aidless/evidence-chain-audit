#!/usr/bin/env python3
"""Build batch4/claims_batch4.jsonl from gold/part*.py and tweets.jsonl."""
from __future__ import annotations
import glob, hashlib, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "claims_batch4.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch4")


def load_part(path):
    name = os.path.basename(path)[:-3]
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.CLAIMS


def main():
    tweets = [json.loads(l) for l in open(os.path.join(HERE, "tweets.jsonl"), encoding="utf-8") if l.strip()]
    order = [t["id"] for t in tweets]
    no = {tid: i + 1 for i, tid in enumerate(order)}
    author = {t["id"]: t.get("screen") for t in tweets}
    allc = []
    for p in sorted(glob.glob(os.path.join(HERE, "gold", "part*.py"))):
        allc += load_part(p)
    by_tid = {tid: [] for tid in order}
    for c in allc:
        if c["tweet_id"] not in by_tid:
            sys.exit(f"unknown tweet_id {c['tweet_id']}")
        by_tid[c["tweet_id"]].append(c)
    missing = [t for t in order if not by_tid[t]]
    if missing:
        sys.exit(f"tweets without claims: {missing}")
    out, k = [], 0
    for tid in order:
        for c in by_tid[tid]:
            k += 1
            out.append({
                "id": f"B4{k:03d}", "tweet_no": no[tid], "theme": "batch4", "author": author[tid],
                "tweet_id": tid, "claim": c["claim"], "claim_type": c["claim_type"],
                "verdict": c["verdict"], "amplification": c.get("amplification", []),
                "conditions": c.get("conditions", []), "evidence": c.get("evidence", []),
                "gold_note": c["gold_note"], "src": f"batch4/evidence_deep/{tid}.json",
            })
    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch4.jsonl\n")
    from collections import Counter
    print(f"wrote {len(out)} claims / {len(order)} tweets -> {OUT}")
    print("sha256", h)
    print("verdict", dict(Counter(r["verdict"] for r in out)))
    print("claims_per_tweet", dict(Counter(r["tweet_no"] for r in out)))


if __name__ == "__main__":
    main()
