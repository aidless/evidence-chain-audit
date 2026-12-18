#!/usr/bin/env python3
"""Build claims_batch3_v2.jsonl = claims_batch3.jsonl (v1, frozen, 131) with
tweet 6 (B3030-B3035) replaced by gold/part_v2_t6.py (aleph-tx evidence retry)."""
from __future__ import annotations
import hashlib, importlib.util, json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "claims_batch3.jsonl")
OUT = os.path.join(HERE, "claims_batch3_v2.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch3_v2")


def main():
    base = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    spec = importlib.util.spec_from_file_location("part_v2_t6", os.path.join(HERE, "gold", "part_v2_t6.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    new = m.CLAIMS
    assert len(new) == 6, len(new)
    new_by_key = {c["claim"]: c for c in new}
    replaced = 0
    out = []
    for r in base:
        if r["tweet_no"] == 6:
            c = new_by_key.get(r["claim"])
            if c is None:
                sys.exit(f"t6 claim not found in part_v2_t6: {r['id']} {r['claim']}")
            nr = dict(r)
            nr["revised_from"] = {k: r[k] for k in ("verdict", "amplification", "conditions", "evidence", "gold_note")}
            nr["verdict"] = c["verdict"]; nr["amplification"] = c.get("amplification", [])
            nr["conditions"] = c.get("conditions", []); nr["evidence"] = c.get("evidence", [])
            nr["gold_note"] = c["gold_note"]; nr["claim_type"] = c["claim_type"]
            nr["revised_in"] = "v2-t6"; nr["revised_on"] = "2026-12-18"
            out.append(nr); replaced += 1
        else:
            out.append(r)
    if replaced != 6:
        sys.exit(f"expected 6 replaced, got {replaced}")
    assert [r["id"] for r in out] == [r["id"] for r in base]
    with open(OUT, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch3_v2.jsonl\n")
    print("wrote", len(out), "->", OUT)
    print("sha256", h)
    print("v1 verdict", dict(Counter(r["verdict"] for r in base)))
    print("v2 verdict", dict(Counter(r["verdict"] for r in out)))


if __name__ == "__main__":
    main()
