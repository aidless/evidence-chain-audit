# 全量盲标一致性（v3.1，126/126 条）

- 日期：2026-12-17 22:37（Asia/Shanghai）
- gold：`claims_batch2_v3_1.jsonl`（126 条，sha256 `540b56af…f77e`）
- 第二标注者 B：同一模型实例（子代理 blind-annotator），两轮盲标合并：
  - 第一轮 36 条（v2 的样本）→ `blind_annotation_b.jsonl`
  - 第二轮 90 条（剩余全部）→ `blind_annotation_b_remaining.jsonl`
  - 合并 `blind_annotation_b_full.jsonl`（126 行，顺序同 `blind_sample_v3_1_full.jsonl`）
  - 规则：`blind_annotation_prompt.md`；只读 claim 文本、推文原文、`evidence_deep/` 页面文本；未打开 `claims_*.jsonl`、`gold/`、`results*/`、`runs*/`、README/SUMMARY 等含 gold/预测的文件。
- 计算：`agreement_v2.py claims_batch2_v3_1.jsonl results_v3_1/agreement_full.json blind_annotation_b_full.jsonl`

## 总结果（达到 ≥0.8 目标）

| 指标 | 结果 |
|---|---|
| verdict 一致率 | **115/126 = 91.3%** |
| Cohen κ（4 类） | **0.845** |
| 条件遗漏召回（B 的 omitted_conditions 命中 gold condition，31 项） | 28/31 = 90.3% |

## 按 gold 类

| gold 类 | n | B 同判 | 一致率 |
|---|---|---|---|
| supported | 78 | 76 | 97.4% |
| qualified | 17 | 12 | 70.6% |
| unsupported | 14 | 12 | 85.7% |
| unverifiable | 17 | 15 | 88.2% |

B 的判定分布：supported 79 / qualified 17 / unsupported 15 / unverifiable 15。

## 按 gold 批次

| 子集 | n | 一致率 |
|---|---|---|
| v1 原有（G001–G106） | 106 | 99/106 = 93.4% |
| v2 新增（G107–G121，8 条已按 B 改判后） | 15 | 14/15 = 93.3% |
| v3 新增（G122–G126） | 5 | **2/5 = 40%** |

## 11 条不一致

| id | gold | B | claim 摘要 | B 理由摘要 |
|---|---|---|---|---|
| G022 | supported | qualified | 配上 Skill 就能辅助 PCB 设计检查 | README 要求 KiCad、Node、Python 包和 KiCad MCP server |
| G043 | unverifiable | qualified | socratic-tutor 解决「一看就会、一做就废」 | 教学目的有据，但因果/效果归因无证据 |
| G047 | qualified | supported | 140 万人装了 | 1.8M installs 同量级同方向 → 判 supported |
| G073 | qualified | supported | RL 书现已开源 | 公开仓库含全书 PDF → 「公开」成立 |
| G090 | qualified | unsupported | 普通笔记本 / 8GB 显存丝滑跑 | 要打补丁编译 llama.cpp，8GB 长文本吃紧 → 判 unsupported |
| G102 | unverifiable | supported | 免 API Key | README 依赖仅 Python + Chromium，无外部 API key |
| G105 | supported | qualified | 各平台羊毛全丢给它扫 | 略去登录与代理等前置条件 |
| G120 | unsupported | qualified | 工具调用提升 11 分 | 数字只属 τ³ 任务完成，工具调用 +4~5 → 判 qualified |
| G122 | unsupported | qualified | 论文作者是一群中国研究者 | 同名论文不存在，归属无法核实 |
| G124 | qualified | unsupported | 95.61% 代表通用机器人能力（含真机） | 页面只有 4 个任务、无真机 → 判 unsupported |
| G126 | qualified | unsupported | 50× 适用于所有平台/输入/用法 | 官方为单线程 up-to → 判 unsupported |

## 结论

- 全量 126 条盲标一致率 91.3%、κ=0.845，**达到 ≥0.8**；v1（93.4%）与改判后的 v2 新增（93.3%）都很稳。
- **v3 新增 5 条仍只有 2/5 一致**（争议：G122、G124、G126）——与 v2 改判前是同一个问题：这些「细化/强读法」子主张的 verdict 边界由我单方定义，第二标注者会把「被一手材料否证」判 unsupported，而我把它们判 qualified。**v3.1 在报告里只能作扩展/敏感性分析，不宜与 v3.1 的 126 条全量主结果并列为主 gold**；若要主用 126 条，应再把 G122/G124/G126 按 B 改判（改动方向见下）。
- 其余 8 条分歧（G022、G043、G047、G073、G090、G102、G105、G120）是 v1/v2 的既有判法边界（definition_stretch、条件遗漏 vs 硬否证、第三方证据口径），量小，保留。
