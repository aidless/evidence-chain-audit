#!/usr/bin/env python3
"""v3.2 = v3.1 + adopt second-annotator B judgments on G122/G124/G126:
G122 unsupported->qualified; G124 qualified->unsupported; G126 qualified->unsupported."""
from __future__ import annotations
import hashlib, json, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
FLIP = {"G122": "qualified", "G124": "unsupported", "G126": "unsupported"}
NOTE = "（v3.2 改判：按全量盲标第二标注者判定；claim/条件/证据未改）"


def main():
    rows = [json.loads(l) for l in open(os.path.join(HERE, "claims_batch2_v3_1.jsonl"), encoding="utf-8") if l.strip()]
    n = 0
    for r in rows:
        if r["id"] in FLIP:
            assert r["verdict"] != FLIP[r["id"]], r["id"]
            r["reclassified_from"] = r["verdict"]
            r["verdict"] = FLIP[r["id"]]
            r["reclassified_in"] = "v3.2"
            r["gold_note"] = r["gold_note"].rstrip() + NOTE
            n += 1
    assert n == 3
    out = os.path.join(HERE, "claims_batch2_v3_2.jsonl")
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(out, "rb").read()).hexdigest()
    open(os.path.join(HERE, "SHA256SUMS_batch2_v3_2"), "w", encoding="utf-8").write(f"{h}  claims_batch2_v3_2.jsonl\n")
    print("v3.2 n", len(rows), "flipped", n, "hash", h, dict(Counter(r["verdict"] for r in rows)))


if __name__ == "__main__":
    main()
