#!/usr/bin/env python3
"""Schema + integrity checks for claims.jsonl (gold set).

Usage: python3 validate.py
Exit 0 = all checks pass.
"""
from __future__ import annotations
import collections, hashlib, json, os, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
VERDICTS = {"supported", "qualified", "unsupported", "unverifiable"}
AMPS = {"condition_omission", "protocol_mismatch", "attribution_mismatch",
        "temporal_misrepresentation", "absolute_overclaim", "base_rate_neglect",
        "evidence_substitution", "definition_stretch", "feasibility_omission",
        "anecdote_generalization", "unsourced"}
REQ = {"id", "tweet_no", "theme", "author", "tweet_id", "claim", "claim_type",
       "verdict", "amplification", "conditions", "evidence", "gold_note", "src"}


def main():
    path = os.path.join(HERE, "claims.jsonl")
    raw = open(path, "rb").read()
    rows = [json.loads(l) for l in raw.decode("utf-8").splitlines() if l.strip()]
    fails = []
    def check(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond:
            fails.append(msg)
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
    check(len(set(str(r["tweet_id"]) for r in rows)) == 34, "34 tweets covered")
    # every tweet_no maps to one tweet_id and one author
    m = collections.defaultdict(set)
    for r in rows:
        m[r["tweet_no"]].add((r["tweet_id"], r["author"]))
    check(all(len(v) == 1 for v in m.values()), "tweet_no -> (tweet_id, author) stable")
    c = collections.Counter(r["verdict"] for r in rows)
    print("verdict_counts", dict(c))
    print("sha256", hashlib.sha256(raw).hexdigest())
    print(f"self_report: PASS={sum(1 for f in fails)==0}")
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
