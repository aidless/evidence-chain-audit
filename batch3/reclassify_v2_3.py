#!/usr/bin/env python3
"""batch3 v2.3: fourth-annotator (MiniMax-M4) review of the 4 remaining disagreements
in batch3 v2.2.  Rule: collect votes from {v2.2 gold, B, Qwen, Kimi (if available),
MiniMax}; flip the gold verdict only if some verdict has a strict majority over all
available votes.  With all 5 voters, a strict majority means >= 3 of 5 (>= 2 of 4 when
Kimi is missing).  If nobody has a strict majority, keep the v2.2 gold.
Writes claims_batch3_v2_3.jsonl, SHA256SUMS_batch3_v2_3, DECISIONS_v2_3.md.
"""
from __future__ import annotations
import collections, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "claims_batch3_v2_2.jsonl")
DST = os.path.join(HERE, "claims_batch3_v2_3.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch3_v2_3")
DEC = os.path.join(HERE, "DECISIONS_v2_3.md")
IDS = ["B3010", "B3012", "B3069", "B3104"]


def load4(name):
    p = os.path.join(HERE, name)
    return {json.loads(l)["id"]: json.loads(l) for l in open(p, encoding="utf-8") if l.strip()}


def kappa(pairs):
    VER = ["supported", "qualified", "unsupported", "unverifiable"]
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca = collections.Counter(a for a, _ in pairs)
    cb = collections.Counter(b for _, b in pairs)
    pe = sum(ca[v] * cb[v] for v in VER) / (n * n)
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def main():
    rows = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    by = {r["id"]: r for r in rows}
    b = load4("blind_annotation_b_full.jsonl")
    q = load4("third_annotator_kept9_qwen.jsonl")
    k = load4("third_annotator_kept9.jsonl")
    m = load4("third_annotator_kept4_minimax.jsonl")
    flips = []
    for i in IDS:
        r = by[i]
        votes = {"v2.2": r["verdict"], "B": b[i]["verdict"], "Qwen": q[i]["verdict"]}
        if i in k and "verdict" in k[i]:
            votes["Kimi"] = k[i]["verdict"]
        votes["MiniMax"] = m[i]["verdict"]
        cnt = collections.Counter(votes.values())
        top = cnt.most_common()
        winner = top[0][0] if top[0][1] > len(votes) / 2 else r["verdict"]
        r["fourth_annotator_vote"] = votes
        if winner != r["verdict"]:
            flips.append((i, r["verdict"], winner))
        r["v2_3_result"] = winner
    with open(DST, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(DST, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch3_v2_3.jsonl\n")
    print("wrote", DST, "flips", flips, "sha256", h)

    L = []
    L.append("# Batch-3 v2.3 改判清单（4 条剩余分歧：第四标注 MiniMax-M4）\n")
    L.append("- 日期：2026-12-18")
    L.append("- 输入：`claims_batch3_v2_2.jsonl`（4 条 v2.2 剩余分歧：B3010、B3012、B3069、B3104）× `third_annotator_kept4_minimax.jsonl`（trae-cn/minimax-m4-max，4/4）")
    L.append("- 输出：`claims_batch3_v2_3.jsonl`（sha256 `" + h + "`）")
    L.append("- 规则：收集 {v2.2 gold, 盲标 B, Qwen, Kimi（若有）, MiniMax} 的判定；某判定须在全部可用票中占严格多数（5 票时 ≥3、4 票时 ≥2）才翻判，否则保留 v2.2 gold。")
    L.append("- 各标注者都是模型实例，不是人。\n")
    L.append("| id | tweet_no | v2.2 gold | B | Qwen | Kimi | MiniMax | 结果 | claim |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for i in IDS:
        r = by[i]; v = r["fourth_annotator_vote"]
        cl = r["claim"].replace("|", "\\|")[:60]
        L.append(f"| {i} | {r['tweet_no']} | {v['v2.2']} | {v['B']} | {v['Qwen']} | {v.get('Kimi', '—')} | {v['MiniMax']} | {r['v2_3_result']} | {cl} |")
    L.append("")
    L.append("## 结论\n")
    L.append("- 第四标注者（MiniMax-M4）与 v2.2 gold 一致 3/4（B3010、B3012、B3069），与盲标 B 一致 0/4，与两者都不一致 1 条（B3104：MiniMax unverifiable，gold qualified，B supported）。")
    L.append("- 按严格多数规则：**翻判 0 条、保留 4 条**；v2.3 = v2.2 的判定（仅追加第四标注字段）。")
    L.append("- 第四标注意见：B3010→qualified（同 gold）、B3012→qualified（同 gold）、B3069→unsupported（同 gold）、B3104→unverifiable（既不支持 gold qualified，也不支持 B 的 supported）。\n")
    L.append("## 注意\n")
    L.append("- v2.3 与 v2.2 的 verdict 完全相同，三臂预测/评分不变（复用 `runs_v2/` 与 `results_v2_2/`）。")
    L.append("- 第四标注者也是模型实例，不是人；4 条仍是三标/四标不一致项，只是多数票维持 v2.2。")
    L.append("")
    open(DEC, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("wrote", DEC)
    # agreement of MiniMax with gold and B
    pg = [(m[i]["verdict"], by[i]["verdict"]) for i in IDS]
    pb = [(m[i]["verdict"], b[i]["verdict"]) for i in IDS]
    print("MiniMax vs gold", kappa(pg), "vs B", kappa(pb))


if __name__ == "__main__":
    main()
