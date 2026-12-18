#!/usr/bin/env python3
"""v2.1 / v3.1: flip 8 disputed v2-new claims from qualified to unsupported
(second-annotator adjudication). Only verdict + bookkeeping fields change;
claim text, conditions, evidence stay identical."""
from __future__ import annotations
import hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FLIP = ["G108", "G109", "G110", "G113", "G115", "G116", "G118", "G119"]
NOTE = "（v2.1 改判：第二标注者盲标判 unsupported 且一手材料直接否证该强读法，两标一致；claim/条件/证据未改）"


def reclassify(src, dst, sums):
    rows = [json.loads(l) for l in open(os.path.join(HERE, src), encoding="utf-8") if l.strip()]
    n = 0
    for r in rows:
        if r["id"] in FLIP:
            assert r["verdict"] == "qualified", (r["id"], r["verdict"])
            r["verdict"] = "unsupported"
            r["reclassified_from"] = "qualified"
            r["reclassified_in"] = "v2.1"
            r["gold_note"] = r["gold_note"].rstrip() + NOTE
            n += 1
    assert n == len(FLIP), n
    with open(os.path.join(HERE, dst), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(os.path.join(HERE, dst), "rb").read()).hexdigest()
    open(os.path.join(HERE, sums), "w", encoding="utf-8").write(f"{h}  {dst}\n")
    from collections import Counter
    print(dst, "n", len(rows), "flipped", n, "hash", h)
    print("  verdict", dict(Counter(r["verdict"] for r in rows)))


if __name__ == "__main__":
    reclassify("claims_batch2_v2.jsonl", "claims_batch2_v2_1.jsonl", "SHA256SUMS_batch2_v2_1")
    reclassify("claims_batch2_v3.jsonl", "claims_batch2_v3_1.jsonl", "SHA256SUMS_batch2_v3_1")
