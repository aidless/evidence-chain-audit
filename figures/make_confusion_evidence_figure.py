#!/usr/bin/env python3
"""Figure 2: batch4 v3 confusion matrices (by arm) and evidence-chain metrics."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
M = json.load(open(os.path.join(AUD, "batch4/results_v3/metrics.json"), encoding="utf-8"))
CLASSES = ["supported", "qualified", "unsupported", "unverifiable"]
SHORT = ["sup", "qual", "unsup", "unver"]
ARMS = [("llm_only", "Closed-book", "#9e9e9e"),
        ("retrieval", "Frozen BM25", "#1f77b4"),
        ("retrieval_openweb", "Open-web", "#ff7f0e")]


def matrix(arm):
    vc = M[arm]["verdict_confusion"]
    mat = np.zeros((4, 4), dtype=int)
    for i, g in enumerate(CLASSES):
        for j, p in enumerate(CLASSES):
            mat[i, j] = vc.get(f"{g}->{p}", 0)
    rowsum = mat.sum(axis=1, keepdims=True)
    return mat, mat / np.maximum(rowsum, 1)


def main():
    fig, axes = plt.subplots(2, 3, figsize=(15, 9.5),
                             gridspec_kw={"height_ratios": [1.25, 1]})
    for j, (arm, name, color) in enumerate(ARMS):
        ax = axes[0, j]
        mat, norm = matrix(arm)
        im = ax.imshow(norm, cmap="Blues", vmin=0, vmax=1)
        for a in range(4):
            for b in range(4):
                ax.text(b, a, f"{mat[a,b]}\n{norm[a,b]*100:.0f}%", ha="center", va="center",
                        fontsize=8, color="white" if norm[a, b] > 0.55 else "black")
        ax.set_xticks(range(4)); ax.set_yticks(range(4))
        ax.set_xticklabels(SHORT, rotation=20, fontsize=8)
        ax.set_yticklabels(SHORT, fontsize=8)
        ax.set_xlabel("predicted", fontsize=9)
        ax.set_ylabel("gold", fontsize=9)
        ax.set_title(f"{name}", fontsize=11)
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)

    ax = axes[1, 0]
    labels = ["claims with >=1\nvalid URL", "URL matches\ngold evidence", "URL validity"]
    keys = ["claims_with_valid_evidence_url", "gold_url_recall", "evidence_url_valid_rate"]
    x = np.arange(len(keys)); w = 0.26
    for k, (arm, name, color) in enumerate(ARMS):
        vals = [M[arm][key] * 100 for key in keys]
        ax.bar(x + (k - 1) * w, vals, width=w, color=color, label=name)
        for xi, v in zip(x + (k - 1) * w, vals):
            ax.text(xi, v + 1.5, f"{v:.1f}", ha="center", va="bottom", fontsize=7)
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylim(0, 118); ax.set_ylabel("%")
    ax.set_title("Evidence-chain metrics (batch4 v3)", fontsize=11)
    ax.grid(axis="y", alpha=0.3); ax.set_axisbelow(True)
    ax.legend(fontsize=7, loc="upper center", ncol=3, framealpha=0.9)

    ax = axes[1, 1]
    # per-class recall by arm
    for k, (arm, name, color) in enumerate(ARMS):
        rec = []
        for g in CLASSES:
            tot = sum(v for kk, v in M[arm]["verdict_confusion"].items() if kk.startswith(g + "->"))
            rec.append(100 * M[arm]["verdict_confusion"].get(g + "->" + g, 0) / tot if tot else 0)
        ax.bar(np.arange(4) + (k - 1) * w, rec, width=w, color=color, label=name)
    ax.set_xticks(range(4)); ax.set_xticklabels(SHORT, fontsize=8)
    ax.set_ylim(0, 110); ax.set_ylabel("recall (%)")
    ax.set_title("Per-class recall (batch4 v3)", fontsize=11)
    ax.grid(axis="y", alpha=0.3); ax.set_axisbelow(True)
    ax.legend(fontsize=7, loc="upper right", framealpha=0.9)

    ax = axes[1, 2]
    # balanced accuracy and majority baseline (25.0)
    vals = [25.0]
    for arm, name, color in ARMS:
        bal = []
        for g in CLASSES:
            tot = sum(v for kk, v in M[arm]["verdict_confusion"].items() if kk.startswith(g + "->"))
            bal.append(M[arm]["verdict_confusion"].get(g + "->" + g, 0) / tot if tot else 0)
        vals.append(100 * sum(bal) / 4)
    cols = ["black", "#9e9e9e", "#1f77b4", "#ff7f0e"]
    ax.bar(range(4), vals, color=cols, width=0.6)
    for i, v in enumerate(vals):
        ax.text(i, v + 1, f"{v:.1f}", ha="center", fontsize=7)
    ax.set_xticks(range(4)); ax.set_xticklabels(["majority", "CB", "BM25", "OW"], fontsize=8)
    ax.set_ylim(0, 70); ax.set_ylabel("balanced accuracy (%)")
    ax.set_title("Balanced accuracy (batch4 v3)", fontsize=11)
    ax.grid(axis="y", alpha=0.3); ax.set_axisbelow(True)

    fig.suptitle("Batch4 v3 (n=132): confusion matrices, per-class recall and evidence-chain metrics", fontsize=13)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    out = os.path.join(HERE, "confusion_evidence_batch4_v3.png")
    fig.savefig(out, dpi=160)
    print("wrote", out)


if __name__ == "__main__":
    main()
