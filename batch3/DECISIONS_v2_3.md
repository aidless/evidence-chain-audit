# Batch-3 v2.3 改判清单（4 条剩余分歧：第四标注 MiniMax-M4）

- 日期：2026-12-18
- 输入：`claims_batch3_v2_2.jsonl`（4 条 v2.2 剩余分歧：B3010、B3012、B3069、B3104）× `third_annotator_kept4_minimax.jsonl`（trae-cn/minimax-m4-max，4/4）
- 输出：`claims_batch3_v2_3.jsonl`（sha256 `40a02a9d1a87bd2e936df3c198a987397397a6852e9a9265ba81523bc7a9ee2e`）
- 规则：收集 {v2.2 gold, 盲标 B, Qwen, Kimi（若有）, MiniMax} 的判定；某判定须在全部可用票中占严格多数（5 票时 ≥3、4 票时 ≥2）才翻判，否则保留 v2.2 gold。
- 各标注者都是模型实例，不是人。

| id | tweet_no | v2.2 gold | B | Qwen | Kimi | MiniMax | 结果 | claim |
|---|---|---|---|---|---|---|---|---|
| B3010 | 2 | qualified | supported | supported | qualified | qualified | qualified | 只用自己的 Google Flow 会员积分创作（无需额外付费或 API key）。 |
| B3012 | 2 | qualified | supported | qualified | qualified | qualified | qualified | 每次创作都先看积分报价，再确认提交（不会直接扣点生成）。 |
| B3069 | 12 | unsupported | qualified | unsupported | unsupported | unsupported | unsupported | 这个开源项目能抓取 Reddit 的帖子和高赞评论。 |
| B3104 | 18 | qualified | supported | qualified | — | unverifiable | qualified | 论文的核心结论是：现在大模型用的「预测下一个词（Next-token）」，在数学上本质就是用「劣质视角」（单篇文档切片） |

## 结论

- 第四标注者（MiniMax-M4）与 v2.2 gold 一致 3/4（B3010、B3012、B3069），与盲标 B 一致 0/4，与两者都不一致 1 条（B3104：MiniMax unverifiable，gold qualified，B supported）。
- 按严格多数规则：**翻判 0 条、保留 4 条**；v2.3 = v2.2 的判定（仅追加第四标注字段）。
- 第四标注意见：B3010→qualified（同 gold）、B3012→qualified（同 gold）、B3069→unsupported（同 gold）、B3104→unverifiable（既不支持 gold qualified，也不支持 B 的 supported）。

## 注意

- v2.3 与 v2.2 的 verdict 完全相同，三臂预测/评分不变（复用 `runs_v2/` 与 `results_v2_2/`）。
- 第四标注者也是模型实例，不是人；4 条仍是三标/四标不一致项，只是多数票维持 v2.2。

