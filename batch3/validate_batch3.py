#!/usr/bin/env python3
"""Schema + integrity checks for batch2/claims_batch3.jsonl (exit 0 = pass)."""
from __future__ import annotations
import collections, hashlib, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLAIMS = os.path.join(HERE, "claims_batch3.jsonl")
TWEETS = os.path.join(HERE, "tweets.jsonl")
VERDICTS = {"supported", "qualified", "unsupported", "unverifiable"}
AMPS = {"condition_omission", "protocol_mismatch", "attribution_mismatch",
        "temporal_misrepresentation", "absolute_overclaim", "base_rate_neglect",
        "evidence_substitution", "definition_stretch", "feasibility_omission",
        "anecdote_generalization", "unsourced"}
REQ = {"id", "tweet_no", "theme", "author", "tweet_id", "claim", "claim_type",
       "verdict", "amplification", "conditions", "evidence", "gold_note", "src"}


def main():
    fails = []

    def check(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond:
            fails.append(msg)

    path = CLAIMS if len(sys.argv) < 2 else sys.argv[1]
    raw = open(path, "rb").read()
    rows = [json.loads(l) for l in raw.decode("utf-8").splitlines() if l.strip()]
    tweets = [json.loads(l) for l in open(TWEETS, encoding="utf-8") if l.strip()]
    tids = {str(t["id"]) for t in tweets}
    check(len(rows) >= 100, f"n_claims>=100 ({len(rows)})")
    ids = [r["id"] for r in rows]
    check(len(ids) == len(set(ids)), "unique ids")
    check(all(REQ <= set(r) for r in rows), "required fields present")
    check(all(r["verdict"] in VERDICTS for r in rows), "verdict vocabulary")
    check(all(isinstance(r["amplification"], list) and set(r["amplification"]) <= AMPS for r in rows),
          "amplification vocabulary")
    check(all(r["conditions"] for r in rows if r["verdict"] in ("qualified", "unsupported")),
          "qualified/unsupported have omitted_conditions")
    check(all(c.get("match") for r in rows for c in r["conditions"]), "condition match keys")
    check(all(any(e["url"].startswith("http") for e in r["evidence"])
              for r in rows if r["evidence"]), "evidence urls")
    check({str(r["tweet_id"]) for r in rows} == tids, f"all {len(tids)} tweets covered")
    m = collections.defaultdict(set)
    for r in rows:
        m[r["tweet_no"]].add((str(r["tweet_id"]), r["author"]))
    check(all(len(v) == 1 for v in m.values()), "tweet_no -> (tweet_id, author) stable")
    check(len({r["tweet_no"] for r in rows}) == len(tids), "tweet_no unique per tweet")
    c = collections.Counter(r["verdict"] for r in rows)
    print("verdict_counts", dict(c))
    print("sha256", hashlib.sha256(raw).hexdigest())
    print(f"self_report: PASS={sum(1 for f in fails)==0}")
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
