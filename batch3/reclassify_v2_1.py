#!/usr/bin/env python3
"""batch3 v2.1: adjudicate the 26 full-blind disagreements (v2 gold vs second annotator).

Reads claims_batch3_v2.jsonl; writes claims_batch3_v2_1.jsonl + SHA256SUMS_batch3_v2_1
and DECISIONS_v2_1.md (改判清单：adopted 17, kept 9).

Rules (SCHEMA §6):
- flip to supported  -> conditions=[], amplification=[] (former conditions kept in reclassified_from_conditions)
- flip to unsupported/qualified/unverifiable -> keep conditions/amplification as stored
"""
from __future__ import annotations
import hashlib, json, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "claims_batch3_v2.jsonl")
DST = os.path.join(HERE, "claims_batch3_v2_1.jsonl")
SUMS = os.path.join(HERE, "SHA256SUMS_batch3_v2_1")
DEC = os.path.join(HERE, "DECISIONS_v2_1.md")
NOTE = "（v2.1 改判：全量盲标分歧复核后采纳第二标注者判定；claim/证据未改）"

# adopted flips: id -> (new verdict, rationale)
ADOPT = {
    "B3008": ("supported", "前提为常规使用条件（Chrome、Flow 账号、版本）；核心流程有 README/Quickstart 支撑，三问全否（§6.1）"),
    "B3045": ("supported", "claim 已写「Python 辅助」；avg@10、256K 上下文属评测协议细节，非改变结论的遗漏（§6.2）"),
    "B3046": ("supported", "claim 限定「数学推理能力」，对照对象（未压缩 4.21B 母模型）与来源一致"),
    "B3064": ("supported", "嵌进内容生成模块即凑成一套运营体系成立；常开电脑/Chrome 登录等属部署条件"),
    "B3070": ("supported", "产出即基于互动数据的选题起点；claim 未声称生成成稿脚本"),
    "B3072": ("supported", "四块功能均有 README 支撑；自托管/AI Key/学习用途声明属使用条件"),
    "B3103": ("supported", "「有数学证明 + 实验数据」为事实；定理理想化条件与实验范围属方法细节（§6.2）"),
    "B3123": ("supported", "「把初步 idea 丢给它做选题评估」为技能设计场景；依赖自报材料属使用方式"),
    "B3019": ("unsupported", "claim 括注「无需安装或授权」与文档（须安装 Skill + 账户授权/登录）直接相反"),
    "B3062": ("unsupported", "国内四家平台只填表停在「待你发布」，不能直接发到这六家"),
    "B3087": ("unsupported", "Cobrain 是远程 MCP、数据离开本机，模型推理也不在本机，「整个过程都在本机跑」不成立"),
    "B3115": ("unsupported", "论文证明幻觉概率可降至统计上可忽略；「永远无法彻底解决/再多数据也不济」与论文结论相反"),
    "B3016": ("qualified", "README 自述 memory-efficient 属实（自报），但无与 Claude Code 的对比基准"),
    "B3017": ("qualified", "README 自述 fast 属实（自报），但无速度基准"),
    "B3083": ("unverifiable", "对在线模型的普遍否定属无一手证据的绝对化观点（§6.3）"),
    "B3101": ("unverifiable", "「拿起来就能使、适合系统地啃」属主观评价（§6.3）"),
    "B3119": ("supported", "论文标题/摘要明确 hallucinations are inevitable；「可能永远无法彻底消除」按字面成立"),
}
# kept gold (disagreement remains)
KEEP = {
    "B3010": "其他功能另需 Gemini/Vertex API Key 并单独计费，「只/无需 API key」的全称读法需限定",
    "B3012": "Flow Music（Lyria 4）路径无预先报价，「每次」不成立",
    "B3031": "「SOTA 模型」「一直」无型号/范围；AI Agent 提交仅 155/790",
    "B3069": "两个开源仓库都不含 Reddit，仅博客第三方 Monid 方案",
    "B3071": "「不用再」是口语化自动化描述，配置前提在同批 claim 已有",
    "B3104": "「数学上本质就是」把作者自定义框架说成已证明定理",
    "B3105": "claim 是「论文给出定理」的陈述，适用条件在同批另条已有",
    "B3116": "inherent 对应 computability 层面，论文原话如此；「不解释实践」另条",
    "B3129": "「首个」是论文 to the best of our knowledge 自述，且有评论异议",
}


def main():
    rows = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    blind = {}
    bp = os.path.join(HERE, "blind_annotation_b_full.jsonl")
    if os.path.exists(bp):
        blind = {json.loads(l)["id"]: json.loads(l) for l in open(bp, encoding="utf-8") if l.strip()}
    seen = set()
    for r in rows:
        i = r["id"]
        if i in ADOPT:
            seen.add(i)
            new, why = ADOPT[i]
            assert new != r["verdict"], (i, new)
            if blind:
                assert blind[i]["verdict"] == new, (i, blind[i]["verdict"], new)
            r["reclassified_from"] = r["verdict"]
            r["reclassified_in"] = "v2.1"
            r["reclassified_reason"] = why
            if new == "supported":
                r["reclassified_from_conditions"] = r.get("conditions", [])
                r["conditions"] = []
                r["amplification"] = []
            r["verdict"] = new
            r["gold_note"] = r["gold_note"].rstrip() + NOTE
        elif i in KEEP:
            seen.add(i)
            r["kept_vs_blind"] = KEEP[i]
    assert seen == (set(ADOPT) | set(KEEP)), (len(seen), len(ADOPT) + len(KEEP))
    with open(DST, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    h = hashlib.sha256(open(DST, "rb").read()).hexdigest()
    open(SUMS, "w", encoding="utf-8").write(f"{h}  claims_batch3_v2_1.jsonl\n")
    print("wrote", len(rows), "flipped", len(ADOPT), "kept", len(KEEP), "sha256", h)
    print("verdict", dict(Counter(r["verdict"] for r in rows)))

    # decisions markdown
    L = []
    L.append("# Batch-3 v2.1 改判清单（全量盲标 26 条分歧的复核）\n")
    L.append("- 日期：2026-12-18（Asia/Shanghai）")
    L.append("- 输入：`claims_batch3_v2.jsonl`（v2 gold）× `blind_annotation_b_full.jsonl`（第二标注者，另一模型实例）")
    L.append("- 输出：`claims_batch3_v2_1.jsonl`（sha256 `" + h + "`）")
    L.append("- 复核规则：SCHEMA §6 实质性门槛（§6.1 三问、§6.2 方法细节≠遗漏/核实者未知≠遗漏、§6.3 观点/主观评价→unverifiable）；采纳=与第二标注者判定一致且有证据/判据支撑；保留=`kept_vs_blind` 字段记录理由\n")
    L.append(f"共 26 条分歧：**采纳改判 {len(ADOPT)} 条，保留 gold {len(KEEP)} 条**。\n")
    L.append("## 采纳改判（17 条）\n")
    L.append("| id | tweet_no | 原 → 新 | claim | 理由 |")
    L.append("|---|---|---|---|---|")
    cmap = {r["id"]: r for r in rows}
    for i, (new, why) in ADOPT.items():
        r = cmap[i]
        old = r["reclassified_from"]
        cl = r["claim"].replace("|", "\\|")[:80]
        L.append(f"| {i} | {r['tweet_no']} | {old} → {new} | {cl} | {why} |")
    L.append("")
    L.append("## 保留 gold（9 条，分歧保留）\n")
    L.append("| id | tweet_no | gold | B | claim | 保留理由 |")
    L.append("|---|---|---|---|---|---|")
    for i, why in KEEP.items():
        r = cmap[i]
        b = blind.get(i, {}).get("verdict", "")
        cl = r["claim"].replace("|", "\\|")[:80]
        L.append(f"| {i} | {r['tweet_no']} | {r['verdict']} | {b} | {cl} | {why} |")
    L.append("")
    open(DEC, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("wrote", DEC)


if __name__ == "__main__":
    main()
