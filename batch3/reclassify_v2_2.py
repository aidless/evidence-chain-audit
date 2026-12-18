#!/usr/bin/env python3
"""batch3 v2.2: re-adjudicate the 9 kept disagreements of v2.1 by third-annotator majority.

Inputs (all in this directory):
  claims_batch3_v2_1.jsonl           current gold
  blind_annotation_b_full.jsonl      blind annotator B (another model instance)
  third_annotator_kept9_qwen.jsonl   Qwen4-35B-A3B, 9/9
  third_annotator_kept9.jsonl        Kimi-K3.1-Pro, 7/9 (2 errors skipped)

Rule (fixed in advance):
  For each of the 9 ids, collect the available verdicts from 4 voters
  {current gold (v2.1), B, Qwen, Kimi}.  If one verdict has a STRICTLY higher
  count than every other verdict, adopt it; on a tie keep the current gold.
  - flip to supported -> conditions=[], amplification=[] (old kept in reclassified_from_conditions)
  - flip to qualified -> conditions/amplification replaced by the consensus conditions
  - flip to unsupported -> keep stored conditions, verdict only
Writes claims_batch3_v2_2.jsonl, SHA256SUMS_batch3_v2_2, DECISIONS_v2_2.md.
"""
from __future__ import annotations
import collections, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "claims_batch3_v2_1.jsonl")
DST = os.path.join(HERE, "claims_batch3_v2_2.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch3_v2_2")
DEC = os.path.join(HERE, "DECISIONS_v2_2.md")
IDS = ["B3010", "B3012", "B3031", "B3069", "B3071", "B3104", "B3105", "B3116", "B3129"]

# Conditions added when a supported -> qualified flip is adopted
# (consensus of B's + Qwen's + Kimi's omitted_conditions, in gold condition format).
ADD_CONDS = {
    "B3071": [
        {"text": "「不用再」并非无条件：需自行配置 API Key（YouTube/TikTok/Reddit 或 ScrapeCreators 等）并在命令行/Claude Code 等环境中运行；免费接口有额度与平台覆盖限制（如每小时 50 次、每天 200 次；抖音无播放量、公众号/小红书不可用、Apify 不支持按单帖 URL 复采），部分平台与字段仍有缺口。",
         "match": ["API Key", "配置", "额度", "覆盖", "限制", "缺口", "命令行", "Claude Code"]},
        {"text": "自动化主要是数据聚合与评论抓取，筛选判断和内容创作仍需人工，并需分步执行扫描与复扫，并非全流程零人工。",
         "match": ["人工", "筛选", "判断", "分步", "扫描"]},
    ],
    "B3105": [
        {"text": "该定理只在总体最优（population optima）与理想化假设下成立：要求每种模态对同一有限世界状态集合是单射渲染，正样本对必须是同一状态的两个真视图而非含噪近似。",
         "match": ["population optima", "总体最优", "理想化", "单射", "两个视图", "两视图", "同一状态"]},
        {"text": "作者承认真实传感器有损、真实训练是有限样本，实际结果还取决于定理未覆盖的归纳偏置；相关细节经二手报道转述，尚无独立复现。",
         "match": ["有限样本", "归纳偏置", "传感器", "有损", "复现", "二手"]},
    ],
    "B3116": [
        {"text": "该「必然性」是论文所述可计算性理论意义下的结果：任意确定性 LM 在无穷多输入构成的集合上无法全部消除幻觉，并非实际输入中必然出现。",
         "match": ["可计算", "无穷", "不可避免", "理论", "innate", "inherent"]},
        {"text": "论文同时证明幻觉概率可随训练数据与算法改进而降低至统计上可忽略，并明言这类可计算性结论原则上无法解释大模型的实际问题。",
         "match": ["统计上可忽略", "统计", "忽略", "可忽略", "实际问题", "解释"]},
    ],
}
AMP = {"B3071": ["condition_omission", "absolute_overclaim"],
       "B3105": ["condition_omission"],
       "B3116": ["condition_omission"]}

WHY = {
    "B3010": "2:2 平票（gold/Kimi=qualified，B/Qwen=supported），平票保留现行 gold",
    "B3012": "qualified 3 票（gold/Qwen/Kimi），保留 gold",
    "B3031": "supported 2 票（B/Qwen；Kimi 503 缺失），对 qualified 1 票，多数翻 supported",
    "B3069": "unsupported 2 票（Qwen/Kimi）为相对多数（gold=unverifiable、B=qualified 各 1 票），翻 unsupported",
    "B3071": "qualified 3 票（B/Qwen/Kimi），翻 qualified",
    "B3104": "qualified 2 票（gold/Qwen；Kimi 502 缺失），对 supported 1 票，保留 gold",
    "B3105": "qualified 3 票（B/Qwen/Kimi），翻 qualified",
    "B3116": "qualified 3 票（B/Qwen/Kimi），翻 qualified",
    "B3129": "supported 3 票（B/Qwen/Kimi），翻 supported",
}


def load(p):
    return {r["id"]: r for r in (json.loads(l) for l in open(p, encoding="utf-8") if l.strip())}


def main():
    rows = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    by = {r["id"]: r for r in rows}
    b = load(os.path.join(HERE, "blind_annotation_b_full.jsonl"))
    q = load(os.path.join(HERE, "third_annotator_kept9_qwen.jsonl"))
    k = load(os.path.join(HERE, "third_annotator_kept9.jsonl"))
    moved = 0
    for i in IDS:
        r = by[i]
        votes = {"v2.1": r["verdict"], "B": b[i]["verdict"], "Qwen": q[i]["verdict"]}
        if i in k and "verdict" in k[i]:
            votes["Kimi"] = k[i]["verdict"]
        cnt = collections.Counter(votes.values())
        top = cnt.most_common()
        if len(top) == 1 or top[0][1] > top[1][1]:
            winner = top[0][0]
        else:
            winner = r["verdict"]  # tie -> keep
        r["reclassified_votes"] = votes
        if winner != r["verdict"]:
            moved += 1
            r["reclassified_from"] = r["verdict"]
            r["reclassified_in"] = "v2.2"
            r["reclassified_reason"] = WHY[i]
            if winner == "supported":
                r["reclassified_from_conditions"] = r.get("conditions", [])
                r["conditions"] = []
                r["amplification"] = []
            elif winner == "qualified":
                if not r.get("conditions"):
                    r["conditions"] = ADD_CONDS[i]
                    r["amplification"] = AMP[i]
            r["verdict"] = winner
            r["gold_note"] = r["gold_note"].rstrip() + "（v2.2 改判：按第三标注多数票复核后改判；claim/证据未改）"
        else:
            r["kept_vs_third"] = WHY[i]
    out = rows
    assert len(out) == len(rows) == 131
    with open(DST, "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(DST, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch3_v2_2.jsonl\n")
    print("wrote", DST, "flipped", moved, "sha256", h)
    print("verdict", dict(collections.Counter(r["verdict"] for r in out)))

    # decisions markdown
    L = []
    L.append("# Batch-3 v2.2 改判清单（9 条保留分歧：第三标注多数票重议）\n")
    L.append("- 日期：2026-12-18（Asia/Shanghai）")
    L.append("- 输入：`claims_batch3_v2_1.jsonl`（现行 gold）× `blind_annotation_b_full.jsonl`（第二标注者 B）× `third_annotator_kept9_qwen.jsonl`（Qwen4-35B-A3B，9/9）× `third_annotator_kept9.jsonl`（Kimi-K3.1-Pro，7/9，2 条 API 失败）")
    L.append("- 输出：`claims_batch3_v2_2.jsonl`（sha256 `" + h + "`）")
    L.append("- 规则（预先固定）：9 条各收集 {v2.1 gold, B, Qwen, Kimi} 的有效判定；某一判定票数严格高于其他 → 采纳；平票保留现行 gold。改判为 supported 清空 conditions/amplification（旧条件存 `reclassified_from_conditions`）；改判为 qualified 时写入共识条件（见脚本 ADD_CONDS）；改判为 unsupported 保留已有 conditions。")
    L.append("- 各标注者都是模型实例，不是人。\n")
    L.append("| id | tweet_no | v2.1 | B | Qwen | Kimi | 多数结果 | claim |")
    L.append("|---|---|---|---|---|---|---|---|")
    for i in IDS:
        r = by[i]
        v = r["reclassified_votes"]
        cl = r["claim"].replace("|", "\\|")[:60]
        L.append(f"| {i} | {r['tweet_no']} | {v['v2.1']} | {v['B']} | {v['Qwen']} | {v.get('Kimi', '—')} | {r['verdict']} | {cl} |")
    L.append("")
    L.append("## 翻判（6 条）\n")
    L.append("| id | 原 → 新 | 依据 |")
    L.append("|---|---|---|")
    for i in IDS:
        r = by[i]
        if "reclassified_from" in r:
            L.append(f"| {i} | {r['reclassified_from']} → {r['verdict']} | {r['reclassified_reason']} |")
    L.append("")
    L.append("## 保留（3 条）\n")
    L.append("| id | gold | 依据 |")
    L.append("|---|---|---|")
    for i in IDS:
        r = by[i]
        if "kept_vs_third" in r:
            L.append(f"| {i} | {r['verdict']} | {r['kept_vs_third']} |")
    L.append("")
    L.append("## 注意\n")
    L.append("- 本次改判是按第三标注者多数票的再次选择（第三标注者本身是模型），κ 进一步抬升同样属选择性复核，不是独立一致性。")
    L.append("- B3071/B3105/B3116 由 supported 翻为 qualified：conditions/amplification 是本次按 B/Qwen/Kimi 的 omitted_conditions 共识新写入的；其余 6 条只改 verdict（B3031、B3129 清空条件；B3069 保留原 conditions）。")
    L.append("- B3010 是 2:2 平票（gold+Kimi vs B+Qwen），按预定规则保留 v2.1 的 qualified。")
    L.append("- Kimi 缺 B3031（503）与 B3104（502）：这两条按 3 名可用标注者计。")
    L.append("")
    open(DEC, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("wrote", DEC)


if __name__ == "__main__":
    main()
