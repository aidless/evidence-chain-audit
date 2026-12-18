# Batch-3 v2.1 保留分歧的第三标注者复核（9 条）

- 日期：2026-12-18（Asia/Shanghai）
- 第三标注者：Qwen4-35B-A3B（`modelscope/Qwen/Qwen4-35B-A3B`，经 local gateway；与 gold/blind 的 DeepSeek 不同模型家族），独立盲标 9 条（只给推文原文 + claim + `evidence_deep` 页面正文截断 6000 字符/页），输出 `third_annotator_kept9_qwen.jsonl`，脚本 `third_annotator_kept9_qwen.py`（同 `third_annotator_kept9.py` 的提示与判据）。
- 对照：`claims_batch3_v2_1.jsonl`（gold）与 `blind_annotation_b_full.jsonl`（第二标注者 B）

## 结果

- 与 gold v2.1 一致：**2/9**（B3012、B3104）；与 B 一致：**6/9**（B3010、B3031、B3071、B3105、B3116、B3129）；两者都不一致：1 条（B3069：gold unverifiable、B qualified、第三 unsupported）。
- Cohen κ（9 条）：gold–third = **−0.34**（一致率 22.2%）；B–third = 0.41（66.7%）。样本小，仅作参考。

| id | claim（截断） | gold v2.1 | B（盲标） | 第三（Qwen） | 一致于 |
|---|---|---|---|---|---|
| B3010 | 只用自己的 Google Flow 会员积分创作（无需额外付费或 API key）。 | qualified | supported | supported | B |
| B3012 | 每次创作都先看积分报价，再确认提交（不会直接扣点生成）。 | qualified | supported | qualified | gold |
| B3031 | 作者一直在用 SOTA（state-of-the-art）模型不断优化 aleph-tx。 | qualified | supported | supported | B |
| B3069 | 这个开源项目能抓取 Reddit 的帖子和高赞评论。 | unverifiable | qualified | unsupported | 两者皆非 |
| B3071 | 做同行对标时，不用再挨个翻主页、抄数据、整理评论。 | supported | qualified | qualified | B |
| B3104 | 论文的核心结论是：现在大模型用的「预测下一个词（Next-token）」，在数学上本质就是用「劣质视角」（单篇文档切片） | qualified | supported | qualified | gold |
| B3105 | 论文给出定理：在「好视角」（同一场景的两个独立观测）上训练的 JEPA 会收敛到同一表征（至多差一个旋转），与训练模态无 | supported | qualified | qualified | B |
| B3116 | 这是大语言模型 inherent 的计算能力限制。 | supported | qualified | qualified | B |
| B3129 | 这是目前公开的首个经典 L[1/2] 亚指数方法。 | qualified | supported | supported | B |

## 处置

- 第三标注者在 9 条保留分歧中 **7/9 不支持 gold**（6 条与 B 一致、1 条与两者都不同），说明这 9 条 gold 判法是「三标不一致」的高争议项；v2.1 的 κ=0.882 提升不改变这些保留项仍不稳的事实。
- 建议：对外把 v2.1 当现行 gold 使用时，对 B3010、B3012、B3031、B3069、B3071、B3104、B3105、B3116、B3129 这 9 条标注为「保留分歧/未决」；若要做 v2.2，应按三标多数（B+Qwen 或 Qwen+blind）逐条重议，而不是把 v2.1 当定论。

## 第二独立标注者（Kimi K3.1 Pro）复核（7/9 有返回）

- 模型：`moonshotai/kimi-k3.1-pro`（经 local gateway，同提示/判据，脚本 `third_annotator_kept9.py`，输出 `third_annotator_kept9.jsonl`）；B3031、B3104 两次返回 503/502（3 次重试均失败），其余 7 条有结果。
- 与 gold v2.1 一致：**2/7**（B3010、B3012）；与 B（盲标）一致：**4/7**（B3071、B3105、B3116、B3129）；两者都不一致：1 条（B3069 unsupported，gold unverifiable / B qualified）；与 Qwen 在两者都有结果的 7 条上一致 6/7（差异在 B3010：Kimi qualified / Qwen supported）。
- 两个第三标注者（Qwen4-35B-A3B、Kimi-K3.1-Pro）都不支持多数保留的 gold 判法；9 条保留分歧仍属未决项。
