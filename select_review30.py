#!/usr/bin/env python3
"""Select the 30-claim disagreement sample for the error-attribution review (C).

Deterministic (seed fixed), stratified to probe the `qualified` boundary:
  S1 (15): gold=qualified  -- sample across themes, preferring claims where at
           least one arm predicted supported/unsupported (boundary cases)
  S2 (8) : gold=supported  -- claims where at least one arm predicted
           qualified/unsupported/unverifiable (over-rejection side)
  S3 (7) : other gold (unsupported/unverifiable) where at least one arm
           predicted supported/qualified/unverifiable mismatch

Writes results/review30.selected.jsonl (one row per claim, with the three
arms' verdicts + gold conditions) and prints a summary.
"""
from __future__ import annotations
import collections, json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
ARMS = ["llm_only", "retrieval", "retrieval_openweb"]


def main():
    rows = [json.loads(l) for l in open(os.path.join(HERE, "claims.jsonl")) if l.strip()]
    pred = {}
    for arm in ARMS:
        p = os.path.join(HERE, "runs", arm + ".predictions.jsonl")
        if os.path.exists(p):
            pred[arm] = {r["id"]: (r.get("pred") or {}) for r in
                         (json.loads(l) for l in open(p) if l.strip())}
    rng = random.Random(20261217)

    def pv(r, arm):
        return pred.get(arm, {}).get(r["id"], {}).get("verdict")

    def disagrees(r):
        return any(pv(r, a) and pv(r, a) != r["verdict"] for a in pred)

    s1 = [r for r in rows if r["verdict"] == "qualified"]
    # boundary-first ordering: claims where some arm said supported or unsupported
    s1_boundary = [r for r in s1 if any(pv(r, a) in ("supported", "unsupported") for a in pred)]
    s1_rest = [r for r in s1 if r not in s1_boundary]
    rng.shuffle(s1_boundary); rng.shuffle(s1_rest)
    sel1 = (s1_boundary + s1_rest)[:15]

    s2 = [r for r in rows if r["verdict"] == "supported"
          and any(pv(r, a) in ("qualified", "unsupported", "unverifiable") for a in pred)]
    rng.shuffle(s2)
    sel2 = s2[:8]

    s3 = [r for r in rows if r["verdict"] in ("unsupported", "unverifiable") and disagrees(r)]
    rng.shuffle(s3)
    sel3 = s3[:7]

    sel = sel1 + sel2 + sel3
    assert len({r["id"] for r in sel}) == len(sel)
    out = []
    for r in sel:
        out.append({
            "id": r["id"], "theme": r["theme"], "claim": r["claim"],
            "gold": r["verdict"], "conditions": [c["text"] for c in r["conditions"]],
            "gold_note": r["gold_note"],
            "pred": {a: pv(r, a) for a in pred},
            "omitted_pred": {a: (pred[a].get(r["id"], {}) or {}).get("omitted_conditions") for a in pred},
            "reason_pred": {a: (pred[a].get(r["id"], {}) or {}).get("reason") for a in pred},
        })
    with open(os.path.join(HERE, "results", "review30.selected.jsonl"), "w") as fh:
        for o in out:
            fh.write(json.dumps(o, ensure_ascii=False) + "\n")
    print("selected", len(out), collections.Counter(o["gold"] for o in out))
    print("pred mix:", collections.Counter(tuple(o["pred"].items()) for o in out).most_common(8))


if __name__ == "__main__":
    main()
