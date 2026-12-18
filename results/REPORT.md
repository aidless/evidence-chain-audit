# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-18 10:18:21
- 子主张：141 条 / 推文：34 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 18.4% [11.0%, 27.6%] | 28.4% [20.7%, 36.9%] | 40.4% [32.0%, 49.7%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 44.7% [34.1%, 55.6%] | 46.8% [38.5%, 55.8%] | 52.1% [40.9%, 63.4%] |
| 条件遗漏召回（gold=qualified 子集） | 32.7% [20.9%, 45.5%] | 38.5% [24.6%, 55.6%] | 55.8% [42.5%, 70.2%] |
| 证据链接有效率（URL micro） | 93.8% [80.0%, 100.0%] | 100.0% [100.0%, 100.0%] | 94.8% [91.5%, 97.8%] |
| 至少给出一条有效证据的 claim 比例 | 6.4% [2.5%, 11.0%] | 63.8% [52.6%, 74.0%] | 93.6% [88.4%, 98.3%] |
| 给出的 URL 命中 gold 证据的比例 | 2.5% [0.0%, 5.1%] | 50.8% [37.0%, 63.7%] | 15.6% [7.4%, 24.2%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 37.2% | 41.5% | 45.7% |
| 条件遗漏召回（严格，gold=qualified 子集） | 26.9% | 34.6% | 46.2% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +9.9pp [+1.6, +17.4] |
| retrieval-llm_only | condition_recall | +2.1pp [-7.8, +11.1] |
| retrieval-llm_only | condition_recall_qualified | +5.8pp [-9.7, +21.4] |
| retrieval-llm_only | condition_recall_strict | +4.3pp [-6.5, +13.5] |
| retrieval-llm_only | condition_recall_qualified_strict | +7.7pp [-6.1, +21.8] |
| retrieval-llm_only | claims_with_valid_evidence_url | +57.4pp [+46.8, +67.9] |
| retrieval-llm_only | gold_url_recall | +48.4pp [+35.0, +62.0] |
| retrieval_openweb-llm_only | verdict_accuracy | +22.0pp [+10.6, +33.1] |
| retrieval_openweb-llm_only | condition_recall | +7.4pp [-3.4, +17.8] |
| retrieval_openweb-llm_only | condition_recall_qualified | +23.1pp [+10.2, +34.6] |
| retrieval_openweb-llm_only | condition_recall_strict | +8.5pp [-1.1, +18.4] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +19.2pp [+8.5, +29.8] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +87.2pp [+80.6, +93.2] |
| retrieval_openweb-llm_only | gold_url_recall | +13.1pp [+4.4, +22.7] |
| retrieval_openweb-retrieval | verdict_accuracy | +12.1pp [+2.0, +21.8] |
| retrieval_openweb-retrieval | condition_recall | +5.3pp [-5.4, +16.7] |
| retrieval_openweb-retrieval | condition_recall_qualified | +17.3pp [+4.0, +31.1] |
| retrieval_openweb-retrieval | condition_recall_strict | +4.3pp [-6.3, +15.7] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | +11.5pp [+0.0, +26.2] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +29.8pp [+20.7, +39.4] |
| retrieval_openweb-retrieval | gold_url_recall | -35.2pp [-47.6, -24.4] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 26 | 40 | 57 |
| miss_condition | 1 | 2 | 3 |
| false_supported | 5 | 2 | 12 |
| overreject_supported | 44 | 43 | 36 |
| overreject_qualified | 48 | 36 | 20 |
| uncertainty_mismatch | 17 | 18 | 13 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 12 | 58.3% | 58.3% | 50.0% |
| anecdote_generalization | 1 | 100.0% | 100.0% | 100.0% |
| attribution_mismatch | 8 | 87.5% | 62.5% | 62.5% |
| base_rate_neglect | 2 | 100.0% | 50.0% | 50.0% |
| condition_omission | 35 | 94.3% | 65.7% | 40.0% |
| definition_stretch | 9 | 88.9% | 77.8% | 44.4% |
| evidence_substitution | 19 | 78.9% | 63.2% | 52.6% |
| feasibility_omission | 4 | 100.0% | 75.0% | 50.0% |
| protocol_mismatch | 3 | 100.0% | 66.7% | 66.7% |
| temporal_misrepresentation | 5 | 100.0% | 80.0% | 40.0% |
| unsourced | 21 | 33.3% | 33.3% | 57.1% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| qualified->unverifiable | 45 |
| supported->unverifiable | 36 |
| unsupported->unverifiable | 16 |
| unverifiable->unverifiable | 14 |
| supported->qualified | 6 |
| unsupported->unsupported | 6 |
| qualified->qualified | 3 |
| unsupported->qualified | 3 |
| qualified->unsupported | 3 |
| supported->supported | 3 |
| supported->unsupported | 2 |
| unverifiable->qualified | 2 |

### retrieval

| gold→pred | n |
|---|---|
| supported->unverifiable | 30 |
| qualified->unverifiable | 25 |
| unsupported->unverifiable | 16 |
| unverifiable->unverifiable | 15 |
| qualified->qualified | 14 |
| supported->qualified | 11 |
| qualified->unsupported | 11 |
| unsupported->unsupported | 7 |
| supported->supported | 4 |
| supported->unsupported | 2 |
| qualified->supported | 2 |
| unsupported->qualified | 2 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| qualified->qualified | 29 |
| supported->qualified | 18 |
| supported->unverifiable | 15 |
| qualified->unsupported | 14 |
| unsupported->unsupported | 12 |
| supported->supported | 11 |
| unverifiable->unsupported | 7 |
| unsupported->qualified | 7 |
| qualified->unverifiable | 6 |
| unsupported->unverifiable | 6 |
| unverifiable->unverifiable | 5 |
| unverifiable->qualified | 4 |
