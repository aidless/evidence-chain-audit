# Batch-3 盲标一致性（36 条）

- 日期：2026-12-17 23:30（Asia/Shanghai）
- gold：`claims_batch3.jsonl`（131 条，sha256 `ae3a351a…f01c`）
- 第二标注者：子代理 b3-blind（另一模型实例），按 `blind_annotation_prompt.md` 盲标 `blind_sample_b3.jsonl`（36 条分层样本：supported 14 / qualified 10 / unsupported 2 / unverifiable 10 抽样），只读 claim + 推文 + `evidence_deep`，未看 gold/预测；输出 `blind_annotation_b.jsonl`。
- 结果（`agreement.json`，`python3 agreement_v2.py ../batch3/claims_batch3.jsonl ../batch3/agreement.json ../batch3/blind_annotation_b.jsonl`）：
  - **verdict 一致率 31/36 = 86.1%，Cohen κ = 0.803（≥0.8，达标）**
  - 条件遗漏命中（B 的 omitted_conditions 命中 gold condition）：20/21
  - B 分布：supported 13 / qualified 11 / unsupported 4 / unverifiable 8

| gold 类 | n | 一致率 |
|---|---|---|
| supported | 14 | 0.929 |
| qualified | 10 | 0.800 |
| unsupported | 2 | 1.000 |
| unverifiable | 10 | 0.800 |

## 5 条分歧

| id | gold | B | 摘要 |
|---|---|---|---|
| B3016 | unverifiable | qualified | Rust 版内存更少：仓库只自述高效，无相对 Claude Code 数据 |
| B3020 | qualified | unsupported | 「可复刻任何爆款视频」：文档列平台清单与访问限制，B 认为被否证 |
| B3069 | unverifiable | qualified | 抓 Reddit：博客实跑显示可抓，但依赖第三方接口 |
| B3114 | supported | qualified | 「无法彻底解决 AI 幻觉」：证明属引用前人，论文核心是「不可避免但统计可忽略」 |
| B3115 | qualified | unsupported | 「永远无法彻底解决」：论文称概率可接近 0，B 判被否证 |

结论：batch3 的 36 条抽样 κ=0.803，刚过线；分歧集中在「强读法」的 qualified vs unsupported（与 batch2 的 v2 新增类似）。
