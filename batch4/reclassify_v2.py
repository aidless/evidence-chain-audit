#!/usr/bin/env python3
"""batch4 v2: adjudicate the 23 full-blind disagreements (claims_batch4.jsonl v1 gold vs blind annotator B).

Reads claims_batch4.jsonl; writes claims_batch4_v2.jsonl + SHA256SUMS_batch4_v2 + DECISIONS_v2.md.
Rules (SCHEMA §6): materiality gate for supported; method details / verifier ignorance != omitted condition;
opinion/unsourced -> unverifiable; conclusion exceeding evidence -> unsupported.
- flip to supported -> conditions=[], amplification=[] (former conditions kept in reclassified_from_conditions)
- flip to qualified -> conditions written from B's omitted_conditions (ADD_CONDS)
"""
from __future__ import annotations
import collections, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "claims_batch4.jsonl")
DST = os.path.join(HERE, "claims_batch4_v2.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch4_v2")
DEC = os.path.join(HERE, "DECISIONS_v2.md")
NOTE = "（v2 改判：全量盲标分歧复核后改判；claim/证据未改）"

# id -> (new verdict, why)
ADOPT = {
    "B4014": ("qualified", "报道只称 Whispy、Heyyyy 为榜单「新面孔」并给出增长，未说明是 11 月新发布产品；同期品类订阅收入环比 −14.0%，属品类内换血。按原样读「新产品」会误导 → qualified（definition_stretch）"),
    "B4022": ("supported", "官方原文 185,000 Google Antigravity agentic scientific workflows；数量一致，「执行轨迹」是口语化转译，平台/科研限定不改变该句成立（§6.1 三问全否）"),
    "B4028": ("supported", "claim 只说清单里有太阳能电池板和离线 AI 模型，未称「只有」；星链与枪支的省略不改变该句真值（§6.1）"),
    "B4049": ("supported", "10.7 亿条签名与 410,566 个私钥均能对上；TLS/SSH/DNSSEC 混入与多数为 Cardano 空钥不改变「扫描 100 多亿、算出约 41 万」这句本身（claim 未写「链上」）"),
    "B4051": ("supported", "约 658 万美元可对上；时点与 98% 集中度不改变「加起来约 660 万美元」这个和"),
    "B4052": ("supported", "102.83 BTC 四舍五入为 103 枚；时点/载体不改变「包括 103 枚 BTC」"),
    "B4110": ("supported", "claim 已写「高压超导温度纪录」；187–272 GPa 属方法细节，不改变该句成立（§6.1）"),
}
KEEP = {
    "B4002": "96.2 亿是 CertiK 口径的毛损失（含已冻结/追回 33 亿美元以上）、截至 12-14，且为厂商自报；按原样读会成全年净损失",
    "B4007": "「吃屁」是推文作者自造的口语定义，按 §6.3 定义性陈述判 supported；证据页无该词不构成反证",
    "B4016": "11 月伴侣类收入环比 −14.2%、头部靠少数重度付费用户支撑，「持续」需限定时点与口径；qualified 成立",
    "B4035": "「翻倍」仅来自 X 帖附图 1（Digg 转述），无官方数据，属无一手来源断言 → unverifiable（§6.3）",
    "B4039": "约 8 小时是 1,600 名使用 AI 的科学家问卷自报均值，非客观测量；按原样读会当成实测省时",
    "B4040": "「连以前做不了、无从下手都能做」是对约 2/3 受访者自述的绝对化改写",
    "B4041": "38% vs 28% 是自报感受且 38% 未过半；「更多科学家倾向于」易读成多数，qualified 成立",
    "B4045": "NaiveAI 官方推文原话 'We've already solved Skydive.'（tweets.jsonl 的 quoted 字段）可直接核对，「官方直接宣称」属实",
    "B4072": "「致敬帖彻底反转」「舆论认定名不副实」无来源可证，报道只显示质疑与部分正面评价并存 → unverifiable（§6.3）",
    "B4074": "「已经无法充分释放」省略高绩效企业重构流程仍能获回报的反例与 2025 截面调查口径，qualified 成立",
    "B4085": "故事来自 12-11 第 2 集（旧研究复盘），推文时最新为第 3 集，「最新播客」时间错位",
    "B4089": "官方是 novel enzyme system；TNW 称酶本身此前已描述，且功能未知、属待验证 conjecture，「以前没人完整描述过」需限定",
    "B4095": "97%/30% 是演讲方自报、无口径与基线（推文以「数据」呈现）；数字有来源，判 qualified 而非 unverifiable",
    "B4099": "「一行代码」「任意冻结模型」与论文（需选层区间/正则化超参、仅约 7 个模型族）相反，结论超出证据 → unsupported",
    "B4104": "69.7% 在 Atlassian AI SDLC 指数逐字对上，claim 明写「该指数显示」；自报口径属方法细节（§6.2）",
    "B4116": "48h/5 组/100+ 均为 Google 自述（CNBC/TNW 标注为 Google 称），漏洞仍在披露流程，无独立复现；qualified 成立",
}
ADD_CONDS = {
    "B4014": [
        {"text": "报道称 Whispy、Heyyyy 等为榜单「新面孔」（下载、月活与订阅收入增长），未说明是 11 月新发布的产品；同期品类合计订阅收入环比下降约 14.0%（另一篇记为 14.2%），头部 Tipsy/PolyBuzz 收入下滑，属品类内部换血而非普遍增长。",
         "match": ["新面孔", "既有", "不是新发布", "未说明", "换血", "环比", "下降", "下滑"]},
    ],
}
AMP = {"B4014": ["definition_stretch"]}


def main():
    rows = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    by = {r["id"]: r for r in rows}
    blind = {}
    bp = os.path.join(HERE, "blind_annotation_b_full.jsonl")
    if os.path.exists(bp):
        blind = {json.loads(l)["id"]: json.loads(l) for l in open(bp, encoding="utf-8") if l.strip()}
    seen = set()
    for i in rows:
        rid = i["id"]
        if rid in ADOPT:
            seen.add(rid)
            new, why = ADOPT[rid]
            assert new != i["verdict"], (rid, new)
            if blind:
                assert blind[rid]["verdict"] == new, (rid, blind[rid]["verdict"], new)
            i["reclassified_from"] = i["verdict"]
            i["reclassified_in"] = "v2"
            i["reclassified_reason"] = why
            if new == "supported":
                i["reclassified_from_conditions"] = i.get("conditions", [])
                i["conditions"] = []
                i["amplification"] = []
            elif new == "qualified":
                i["conditions"] = ADD_CONDS[rid]
                i["amplification"] = AMP[rid]
            i["verdict"] = new
            i["gold_note"] = i["gold_note"].rstrip() + NOTE
        elif rid in KEEP:
            seen.add(rid)
            i["kept_vs_blind"] = KEEP[rid]
    assert seen == (set(ADOPT) | set(KEEP)), (len(seen), len(ADOPT) + len(KEEP))
    with open(DST, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(DST, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch4_v2.jsonl\n")
    print("wrote", len(rows), "flipped", len(ADOPT), "kept", len(KEEP), "sha256", h)
    print("verdict", dict(collections.Counter(r["verdict"] for r in rows)))

    L = []
    L.append("# Batch-4 v2 改判清单（全量盲标 23 条分歧的复核）\n")
    L.append("- 日期：2026-12-18（Asia/Shanghai）")
    L.append("- 输入：`claims_batch4.jsonl`（v1 gold）× `blind_annotation_b_full.jsonl`（第二标注者，另一模型实例，132 条全量）")
    L.append("- 输出：`claims_batch4_v2.jsonl`（sha256 `" + h + "`）")
    L.append("- 复核规则：SCHEMA §6 实质性门槛（§6.1 三问、§6.2 方法细节≠遗漏、§6.3 观点/无出处→unverifiable、结论超出证据→unsupported）；采纳=与第二标注者判定一致且有证据/判据支撑；保留=`kept_vs_blind` 记录理由\n")
    L.append(f"共 23 条分歧：**采纳改判 {len(ADOPT)} 条，保留 gold {len(KEEP)} 条**。\n")
    L.append("## 采纳改判（7 条）\n")
    L.append("| id | tweet_no | 原 → 新 | claim | 理由 |")
    L.append("|---|---|---|---|---|")
    for rid, (new, why) in ADOPT.items():
        r = by[rid]
        cl = r["claim"].replace("|", "\\|")[:70]
        L.append(f"| {rid} | {r['tweet_no']} | {r['reclassified_from']} → {new} | {cl} | {why} |")
    L.append("")
    L.append("## 保留 gold（16 条，分歧保留）\n")
    L.append("| id | tweet_no | gold | B | claim | 保留理由 |")
    L.append("|---|---|---|---|---|---|")
    for rid, why in KEEP.items():
        r = by[rid]
        b = blind.get(rid, {}).get("verdict", "")
        cl = r["claim"].replace("|", "\\|")[:70]
        L.append(f"| {rid} | {r['tweet_no']} | {r['verdict']} | {b} | {cl} | {why} |")
    L.append("")
    L.append("## 注意\n")
    L.append("- 这是按第二标注者判定对 23 条分歧的复核（像 batch3 v2.1），不是独立一致性；改判后 κ 抬升属选择性复核。")
    L.append("- B4014 是唯一 supported→qualified 翻判：条件与 amplification 是本次按 B 的 omitted_conditions 写入的。其余 6 条 qualified→supported 清空 conditions（旧条件存 `reclassified_from_conditions`）。")
    L.append("- batch4 的 gold 由 4 个子代理起草，此前只做过结构校验；本次复核只动这 23 条，其余 109 条未逐条独立复核。")
    L.append("")
    open(DEC, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("wrote", DEC)


if __name__ == "__main__":
    main()
