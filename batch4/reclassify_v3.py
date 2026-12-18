#!/usr/bin/env python3
"""batch4 v3: apply the batch3-v2.2-style majority rule to the 16 disagreements
retained in batch4 v2, with three voters {v2 gold, blind annotator B, Qwen4-35B-A3B}.

Rule (fixed in DECISIONS_v3.md): a verdict needs 2 of 3 votes (strict majority);
a three-way split keeps the current gold.  The third-annotator file is
third_annotator_kept16_qwen.jsonl (16/16).
Writes claims_batch4_v3.jsonl, SHA256SUMS_batch4_v3, DECISIONS_v3.md.
"""
from __future__ import annotations
import collections, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "claims_batch4_v2.jsonl")
DST = os.path.join(HERE, "claims_batch4_v3.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch4_v3")
DEC = os.path.join(HERE, "DECISIONS_v3.md")
NOTE = "（v3 改判：batch4 保留 16 条分歧按 {v2 gold, B, Qwen} 多数票复核后改判；claim/证据未改）"

WHY = {
    "B4002": "B 与 Qwen 同判 supported（2/3）：96.2 亿是 CertiK 报告原文 headline，口径细节属方法/范围细节",
    "B4007": "B 与 Qwen 同判 unverifiable（2/3）：作者自造术语的定义在证据中没有一手来源",
    "B4035": "B 与 Qwen 同判 qualified（2/3）：AECI 年增速 15.3→~33（约 2.16 倍）来自 X 帖附图解读，非官方数据，需限定",
    "B4072": "B 与 Qwen 同判 unsupported（2/3）：证据只显示质疑，未出现「致敬帖」「彻底反转」或「舆论认定」",
    "B4074": "B 与 Qwen 同判 unverifiable（2/3）：「已经无法充分释放」是作者判断，无一手数据可证",
    "B4085": "B 与 Qwen 同判 supported（2/3）：故事确出自 Anthropic 播客（第 2 集原始故事、第 3 集后续），claim 未称「首发/最新发现」",
    "B4116": "B 与 Qwen 同判 supported（2/3）：48h/5 组/100+ 多零日漏洞有 Google 及多家媒体一致报道，厂商自述不改变 claim 真值",
}
KEEP = {
    "B4016": "Qwen 与 v2 gold 同判 qualified（2/3）：11 月伴侣类收入环比 −14.2%，「持续」需限定时点与口径",
    "B4039": "Qwen 与 gold 同判 qualified（2/3）：约 8 小时是 1,600 名科学家的问卷自报均值",
    "B4040": "Qwen 与 gold 同判 qualified（2/3）：约 2/3 受访者自述，非客观测量",
    "B4041": "Qwen 与 gold 同判 qualified（2/3）：38% vs 28% 是自报感受且 38% 未过半",
    "B4045": "三票各一（gold supported / B unverifiable / Qwen unsupported），按规则保留 gold",
    "B4089": "Qwen 与 gold 同判 qualified（2/3）：官方是 novel enzyme system，酶此前已被描述且功能未知",
    "B4095": "三票各一（gold qualified / B unverifiable / Qwen supported），按规则保留 gold",
    "B4099": "Qwen 与 gold 同判 unsupported（2/3）：「一行代码」「任意冻结模型」超出证据",
    "B4104": "三票各一（gold supported / B qualified / Qwen unverifiable），按规则保留 gold",
}
ADD_AMP = {"B4007": ["unsourced"]}


def main():
    rows = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    by = {r["id"]: r for r in rows}
    b = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(HERE, "blind_annotation_b_full.jsonl"), encoding="utf-8") if l.strip()}
    q = {json.loads(l)["id"]: json.loads(l) for l in open(os.path.join(HERE, "third_annotator_kept16_qwen.jsonl"), encoding="utf-8") if l.strip()}
    ids = list(WHY) + list(KEEP)
    assert set(ids) == set(q), (len(ids), len(q))
    moved = 0
    for i in ids:
        r = by[i]
        votes = {"v2": r["verdict"], "B": b[i]["verdict"], "Qwen": q[i]["verdict"]}
        cnt = collections.Counter(votes.values())
        top = cnt.most_common()
        if top[0][1] >= 2 and top[0][0] != r["verdict"]:
            new = top[0][0]
            moved += 1
            r["reclassified_from"] = r["verdict"]
            r["reclassified_in"] = "v3"
            r["reclassified_reason"] = WHY[i]
            r["reclassified_votes"] = votes
            if new == "supported":
                r["reclassified_from_conditions"] = r.get("conditions", [])
                r["conditions"] = []
                r["amplification"] = []
            elif new == "unverifiable" and not r.get("conditions"):
                r["amplification"] = ADD_AMP.get(i, r.get("amplification") or ["unsourced"])
            r["verdict"] = new
            r["gold_note"] = r["gold_note"].rstrip() + NOTE
        else:
            r["kept_vs_third"] = KEEP[i]
            r["reclassified_votes"] = votes
    with open(DST, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(DST, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch4_v3.jsonl\n")
    print("wrote", len(rows), "flipped", moved, "sha256", h)
    print("verdict", dict(collections.Counter(r["verdict"] for r in rows)))

    L = []
    L.append("# Batch-4 v3 改判清单（保留 16 条分歧：三标多数票）\n")
    L.append("- 日期：2026-12-18（Asia/Shanghai）")
    L.append("- 输入：`claims_batch4_v2.jsonl`（v2 gold）× `blind_annotation_b_full.jsonl`（盲标 B）× `third_annotator_kept16_qwen.jsonl`（Qwen4-35B-A3B，16/16）")
    L.append("- 输出：`claims_batch4_v3.jsonl`（sha256 `" + h + "`）")
    L.append("- 规则（预先固定，与 batch3 v2.2 相同）：{v2 gold, B, Qwen} 三票，某判定需 2/3 票才翻；三票各一保留现行 gold。改判为 supported 清空 conditions/amplification（旧条件存 `reclassified_from_conditions`）；改判为 unverifiable 且无 conditions 时 amplification 置 `unsourced`。")
    L.append("- 各标注者都是模型实例，不是人。\n")
    L.append("| id | tweet_no | v2 gold | B | Qwen | 结果 | claim |")
    L.append("|---|---|---|---|---|---|---|")
    for i in ids:
        r = by[i]
        v = r["reclassified_votes"]
        cl = r["claim"].replace("|", "\\|")[:60]
        L.append(f"| {i} | {r['tweet_no']} | {v['v2']} | {v['B']} | {v['Qwen']} | {r['verdict']} | {cl} |")
    L.append("")
    L.append("## 翻判（7 条）\n")
    L.append("| id | 原 → 新 | 依据 |")
    L.append("|---|---|---|")
    for i in WHY:
        r = by[i]
        L.append(f"| {i} | {r['reclassified_from']} → {r['verdict']} | {r['reclassified_reason']} |")
    L.append("")
    L.append("## 保留（9 条）\n")
    L.append("| id | gold | 依据 |")
    L.append("|---|---|---|")
    for i in KEEP:
        r = by[i]
        L.append(f"| {i} | {r['verdict']} | {r['kept_vs_third']} |")
    L.append("")
    L.append("## 注意\n")
    L.append("- 这是按标注者多数票的又一次选择性复核；κ 抬升不是独立一致性。")
    L.append("- B4002、B4085、B4116 由 qualified 翻 supported 清空条件（旧条件保留在 `reclassified_from_conditions`）；B4007 supported→unverifiable 加 `unsourced`；B4035、B4072、B4074 保留原有 conditions。")
    L.append("- v2 冻结保留；本文件只改上述 7 条。")
    L.append("")
    open(DEC, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("wrote", DEC)


if __name__ == "__main__":
    main()
