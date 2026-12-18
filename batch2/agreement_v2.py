#!/usr/bin/env python3
"""Inter-annotator agreement between gold (claims_batch2_v2) and blind annotator B."""
from __future__ import annotations
import collections, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VERDICTS = ["supported", "qualified", "unsupported", "unverifiable"]


def cohen_kappa(pairs):
    n = len(pairs)
    po = sum(1 for a, b in pairs if a == b) / n
    ca = collections.Counter(a for a, _ in pairs)
    cb = collections.Counter(b for _, b in pairs)
    pe = sum(ca[v] * cb[v] for v in VERDICTS) / (n * n)
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def cond_hit(claim, b):
    txt = " ".join(b.get("omitted_conditions") or [])
    tl = txt.lower()
    res = [any(m.lower() in tl for m in c["match"]) for c in claim.get("conditions", [])]
    return res


def main():
    claims_name = sys.argv[1] if len(sys.argv) > 1 else "claims_batch2_v2.jsonl"
    out_name = sys.argv[2] if len(sys.argv) > 2 else "agreement.json"
    gold = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(HERE, claims_name), encoding="utf-8") if l.strip()}
    blind_name = sys.argv[3] if len(sys.argv) > 3 else "blind_annotation_b.jsonl"
    blind = {}
    for l in open(os.path.join(HERE, blind_name), encoding="utf-8"):
        if l.strip():
            r = json.loads(l)
            blind[r["id"]] = r
    ids = sorted(blind)
    pairs = [(gold[i]["verdict"], blind[i]["verdict"]) for i in ids]
    po, kappa = cohen_kappa(pairs)
    conf = collections.Counter(f"{g}->{b}" for g, b in pairs)
    per_class = {}
    for v in VERDICTS:
        gg = [i for i in ids if gold[i]["verdict"] == v]
        if gg:
            per_class[v] = {"n": len(gg), "agree": round(sum(1 for i in gg if blind[i]["verdict"] == v) / len(gg), 3)}
    # condition agreement (gold has conditions)
    ch = []
    for i in ids:
        if gold[i].get("conditions"):
            h = cond_hit(gold[i], blind[i])
            ch += h
    disagree = []
    for i in ids:
        if gold[i]["verdict"] != blind[i]["verdict"]:
            disagree.append({"id": i, "tweet_no": gold[i]["tweet_no"], "gold": gold[i]["verdict"],
                             "b": blind[i]["verdict"], "claim": gold[i]["claim"][:120],
                             "b_reason": (blind[i].get("reason") or "")[:200],
                             "gold_note": gold[i]["gold_note"][:200]})
    out = {"n": len(ids), "accuracy": round(po, 4), "cohen_kappa": round(kappa, 4),
           "confusion": dict(conf), "per_gold_class": per_class,
           "condition_hits": f"{sum(ch)}/{len(ch)}",
           "disagreements": disagree,
           "blind_verdict_counts": dict(collections.Counter(b for _, b in pairs))}
    outdir = os.path.join(HERE, os.path.dirname(out_name) or ".")
    os.makedirs(outdir, exist_ok=True)
    json.dump(out, open(os.path.join(HERE, out_name), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"n={len(ids)} verdict agreement={po:.3f} kappa={kappa:.3f}")
    print("blind verdict counts", out["blind_verdict_counts"])
    print("per_gold_class", per_class)
    print("condition_hits (blind omitted_conditions)", out["condition_hits"])
    print("disagreements", len(disagree))
    for d in disagree:
        print("  ", d["id"], d["gold"], "vs", d["b"], "|", d["claim"][:60], "|", d["b_reason"][:100])


if __name__ == "__main__":
    main()
