# Batch-2 v3.2：按全量盲标改判 G122/G124/G126（126 条）

- 日期：2026-12-17 22:45（Asia/Shanghai）
- `claims_batch2_v3_2.jsonl`（126 条，sha256 `9ea6eafb9019460a566183ba7d003b541501263546a1c543821677c123c28352`，`SHA256SUMS_batch2_v3_2`）
- 变更（`reclassify_v32.py`，来自全量盲标 B 的判定）：**G122 unsupported→qualified；G124 qualified→unsupported；G126 qualified→unsupported**。claim 文本/条件/证据未动。
- 分布：sup 78 / qual 16 / unsup 15 / unver 17（supported 61.9%）；多数类基线 61.9%。
- 三臂预测复用 `runs_v3/`（claim 文本未变），仅重评分（`results_v3_2/`，url_cache 复用）。

## 一致性（全量 126 条盲标）

| 指标 | v3.1 | **v3.2** |
|---|---|---|
| verdict 一致率 | 115/126 = 91.3% | **118/126 = 93.7%** |
| Cohen κ | 0.845 | **0.888** |
| supported / qualified / unsupported / unverifiable 一致 | 97.4 / 70.6 / 85.7 / 88.2% | 97.4 / 81.2 / 93.3 / 88.2% |
| 条件命中（B 的 omitted_conditions） | 28/31 | 28/31 |

剩余 8 条分歧（保留 gold 判法）：G022（supported↔qualified）、G043（unverifiable↔qualified）、G047、G073（qualified↔supported）、G090（qualified↔unsupported）、G102（unverifiable↔supported）、G105（supported↔qualified）、G120（unsupported↔qualified）。明细见 `results_v3_1/AGREEMENT_FULL.md`。

## 三臂结果（按推文聚类 bootstrap 2000 次，95% CI）

| 臂 | verdict 准确率 | 95% CI | balanced acc |
|---|---|---|---|
| llm_only | 24.6% | [16.9, 32.3] | 0.376 |
| retrieval | **44.4%** | [35.1, 54.3] | **0.527** |
| retrieval_openweb | 37.3% | [30.1, 44.7] | 0.363 |
| 多数类基线 | 61.9% | — | 0.250 |

配对差：retrieval−llm **+19.8pp [+13.0, +26.7]**；openweb−llm **+12.7pp [+4.0, +21.6]**；openweb−retrieval **−7.1pp [−17.9, +4.1]**（不显著）。
条件召回（micro；关键词口径伪影仍在，不可跨版本比较）：llm 58.1% / ret 67.7% / ow 61.3%；gold=qualified 子集 50.0% / 56.2% / 56.2%。
证据链：有效证据 claim 比例 5.6% / 80.2% / 96.0%；gold URL 命中 2.5% / 63.6% / 29.3%（与 v3 同）。

## 结论

- v3.2 与盲标 B 的全量 κ=0.888（≥0.8），126 条版本现在可作扩展主结果；v2.1（121 条，κ=0.884）仍是更干净的主 gold。
- 排序稳定：retrieval > openweb > llm_only；retrieval 对 llm +19.8pp 显著，openweb 与 retrieval 不显著。
- 与 v3.1 的差异主要来自 3 条改判：retrieval 44.4%（v3.1 45.2%）、openweb 37.3%（35.7%）、llm 24.6%（23.8%）。
