# Batch-3 v2.2 改判清单（9 条保留分歧：第三标注多数票重议）

- 日期：2026-12-18（Asia/Shanghai）
- 输入：`claims_batch3_v2_1.jsonl`（现行 gold）× `blind_annotation_b_full.jsonl`（第二标注者 B）× `third_annotator_kept9_qwen.jsonl`（Qwen4-35B-A3B，9/9）× `third_annotator_kept9.jsonl`（Kimi-K3.1-Pro，7/9，2 条 API 失败）
- 输出：`claims_batch3_v2_2.jsonl`（sha256 `bda579537dadf2d13365d084fd61b0dcbe3ce5797fe87b9f1eb454e863bfd8fb`）
- 规则（预先固定）：9 条各收集 {v2.1 gold, B, Qwen, Kimi} 的有效判定；某一判定票数严格高于其他 → 采纳；平票保留现行 gold。改判为 supported 清空 conditions/amplification（旧条件存 `reclassified_from_conditions`）；改判为 qualified 时写入共识条件（见脚本 ADD_CONDS）；改判为 unsupported 保留已有 conditions。
- 各标注者都是模型实例，不是人。

| id | tweet_no | v2.1 | B | Qwen | Kimi | 多数结果 | claim |
|---|---|---|---|---|---|---|---|
| B3010 | 2 | qualified | supported | supported | qualified | qualified | 只用自己的 Google Flow 会员积分创作（无需额外付费或 API key）。 |
| B3012 | 2 | qualified | supported | qualified | qualified | qualified | 每次创作都先看积分报价，再确认提交（不会直接扣点生成）。 |
| B3031 | 6 | qualified | supported | supported | — | supported | 作者一直在用 SOTA（state-of-the-art）模型不断优化 aleph-tx。 |
| B3069 | 12 | unverifiable | qualified | unsupported | unsupported | unsupported | 这个开源项目能抓取 Reddit 的帖子和高赞评论。 |
| B3071 | 12 | supported | qualified | qualified | qualified | qualified | 做同行对标时，不用再挨个翻主页、抄数据、整理评论。 |
| B3104 | 18 | qualified | supported | qualified | — | qualified | 论文的核心结论是：现在大模型用的「预测下一个词（Next-token）」，在数学上本质就是用「劣质视角」（单篇文档切片） |
| B3105 | 18 | supported | qualified | qualified | qualified | qualified | 论文给出定理：在「好视角」（同一场景的两个独立观测）上训练的 JEPA 会收敛到同一表征（至多差一个旋转），与训练模态无 |
| B3116 | 20 | supported | qualified | qualified | qualified | qualified | 这是大语言模型 inherent 的计算能力限制。 |
| B3129 | 22 | qualified | supported | supported | supported | supported | 这是目前公开的首个经典 L[1/2] 亚指数方法。 |

## 翻判（6 条）

| id | 原 → 新 | 依据 |
|---|---|---|
| B3031 | qualified → supported | supported 2 票（B/Qwen；Kimi 503 缺失），对 qualified 1 票，多数翻 supported |
| B3069 | unverifiable → unsupported | unsupported 2 票（Qwen/Kimi）为相对多数（gold=unverifiable、B=qualified 各 1 票），翻 unsupported |
| B3071 | supported → qualified | qualified 3 票（B/Qwen/Kimi），翻 qualified |
| B3105 | supported → qualified | qualified 3 票（B/Qwen/Kimi），翻 qualified |
| B3116 | supported → qualified | qualified 3 票（B/Qwen/Kimi），翻 qualified |
| B3129 | qualified → supported | supported 3 票（B/Qwen/Kimi），翻 supported |

## 保留（3 条）

| id | gold | 依据 |
|---|---|---|
| B3010 | qualified | 2:2 平票（gold/Kimi=qualified，B/Qwen=supported），平票保留现行 gold |
| B3012 | qualified | qualified 3 票（gold/Qwen/Kimi），保留 gold |
| B3104 | qualified | qualified 2 票（gold/Qwen；Kimi 502 缺失），对 supported 1 票，保留 gold |

## 注意

- 本次改判是按第三标注者多数票的再次选择（第三标注者本身是模型），κ 进一步抬升同样属选择性复核，不是独立一致性。
- B3071/B3105/B3116 由 supported 翻为 qualified：conditions/amplification 是本次按 B/Qwen/Kimi 的 omitted_conditions 共识新写入的；其余 6 条只改 verdict（B3031、B3129 清空条件；B3069 保留原 conditions）。
- B3010 是 2:2 平票（gold+Kimi vs B+Qwen），按预定规则保留 v2.1 的 qualified。
- Kimi 缺 B3031（503）与 B3104（502）：这两条按 3 名可用标注者计。

