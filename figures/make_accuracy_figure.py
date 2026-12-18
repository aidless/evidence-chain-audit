#!/usr/bin/env python3
"""Figure: four-class verdict accuracy and balanced accuracy across gold versions (current gold)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.dirname(HERE)
VERSIONS = [
    ("v0 v1", "results_v1/metrics.json", 0.355),
    ("batch2\nv2.1", "batch2/results_v2_1/metrics.json", 0.6446),
    ("batch2\nv3.2", "batch2/results_v3_2/metrics.json", 0.6190),
    ("batch3\nv2.2", "batch3/results_v2_2/metrics.json", 75/131),
    ("batch4\nv2", "batch4/results_v2/metrics.json", 0.5985),
]
ARMS = [("llm_only", "Closed-book", "#9e9e9e"),
        ("retrieval", "Frozen-corpus BM25", "#1f77b4"),
        ("retrieval_openweb", "Open-web", "#ff7f0e")]


def balanced(m, arm):
    vc = m[arm]["verdict_confusion"]
    rec = []
    for g in ("supported", "qualified", "unsupported", "unverifiable"):
        tot = sum(v for k, v in vc.items() if k.startswith(g + "->"))
        if tot:
            rec.append(vc.get(g + "->" + g, 0) / tot)
    return sum(rec) / len(rec)


def main():
    data = []
    for label, rel, maj in VERSIONS:
        m = json.load(open(os.path.join(AUD, rel), encoding="utf-8"))
        data.append((label, maj, m))
    x = range(len(data))
    w = 0.26
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.6), sharey=False)
    for ax, getter, title, ymax in (
        (axes[0], lambda m, a: m[a]["verdict_accuracy"] * 100, "(a) Four-class verdict accuracy (%)", 100),
        (axes[1], lambda m, a: balanced(m, a) * 100, "(b) Balanced accuracy (macro recall, %)", 100),
    ):
        for j, (arm, name, color) in enumerate(ARMS):
            vals = [getter(m, arm) for _, _, m in data]
            ax.bar([i + (j - 1) * w for i in x], vals, width=w, color=color, label=name)
        if getter is None:
            pass
    # majority-class markers on left panel only
    for i, (_, maj, _) in enumerate(data):
        axes[0].plot([i - 1.5 * w, i + 1.5 * w], [maj * 100, maj * 100], color="black", linestyle="--", linewidth=1.2)
        axes[0].text(i, maj * 100 + 1.6, f"{maj*100:.1f}", ha="center", va="bottom", fontsize=8)
    axes[0].plot([], [], color="black", linestyle="--", label="Majority-class baseline")
    for ax, title in zip(axes, ["(a) Four-class verdict accuracy (%)", "(b) Balanced accuracy (macro recall, %)"]):
        ax.set_title(title, fontsize=11)
        ax.set_xticks(list(x))
        ax.set_xticklabels([d[0] for d in data], fontsize=9)
        ax.set_ylim(0, 76)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, fontsize=8, loc="lower center", ncol=4, framealpha=0.9)
    fig.suptitle("Verdict accuracy vs. majority-class baseline, by gold version (n=121-141 claims each)",
                 fontsize=12)
    fig.tight_layout(rect=[0, 0.06, 1, 0.95])
    out = os.path.join(HERE, "accuracy_by_gold_version.png")
    fig.savefig(out, dpi=160)
    print("wrote", out)


if __name__ == "__main__":
    main()
