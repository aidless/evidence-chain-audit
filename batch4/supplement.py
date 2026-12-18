#!/usr/bin/env python3
"""Batch-2 imbalance-aware supplement: majority baseline, balanced accuracy, per-class recall.

Reads claims_batch4.jsonl + runs/*.predictions.jsonl, writes results/supplement.json
and prints a markdown table.
"""
from __future__ import annotations
import argparse, collections, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
VERDICTS = ["supported", "qualified", "unsupported", "unverifiable"]


def load_preds(path):
    out = {}
    if not os.path.exists(path):
        return out
    for l in open(path, encoding="utf-8"):
        if l.strip():
            r = json.loads(l)
            out[r["id"]] = (r.get("pred") or {}).get("verdict")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--claims", default="claims_batch4.jsonl")
    ap.add_argument("--runs-dir", default="runs")
    ap.add_argument("--out", default="results/supplement.json")
    args = ap.parse_args()
    rows = [json.loads(l) for l in open(os.path.join(HERE, args.claims), encoding="utf-8") if l.strip()]
    n = len(rows)
    gold = collections.Counter(r["verdict"] for r in rows)
    majority = gold.most_common(1)[0][0]
    maj_acc = gold[majority] / n
    res = {"n": n, "gold_dist": dict(gold), "majority_class": majority,
           "majority_baseline_accuracy": round(maj_acc, 4), "arms": {}}
    arms = {"majority": {r["id"]: majority for r in rows}}
    for arm in ("llm_only", "retrieval", "retrieval_openweb"):
        p = load_preds(os.path.join(HERE, args.runs_dir, arm + ".predictions.jsonl"))
        if p:
            arms[arm] = p
    print(f"n={n} majority={majority} majority_acc={maj_acc:.3f}")
    for arm, preds in arms.items():
        acc = sum(1 for r in rows if preds.get(r["id"]) == r["verdict"]) / n
        recalls = {}
        for v in VERDICTS:
            ids = [r["id"] for r in rows if r["verdict"] == v]
            if ids:
                recalls[v] = round(sum(1 for i in ids if preds.get(i) == v) / len(ids), 4)
        bal = sum(recalls.values()) / len(recalls)
        res["arms"][arm] = {"accuracy": round(acc, 4), "balanced_accuracy": round(bal, 4),
                            "recall_by_verdict": recalls}
        print(f"{arm:16s} acc={acc:.3f} bal_acc={bal:.3f} recall={recalls}")
    out = os.path.join(HERE, args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
    print("wrote", out)


if __name__ == "__main__":
    main()
