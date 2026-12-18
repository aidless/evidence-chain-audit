# 证据链审计 baseline 结果（gold v1）

- 生成时间：2026-12-17 14:47:23
- 子主张：141 条 / 推文：34 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 19.1% [11.3%, 28.7%] | 28.4% [20.7%, 37.0%] | 41.8% [33.3%, 51.1%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 44.6% [34.0%, 55.3%] | 46.7% [38.3%, 55.4%] | 52.2% [41.0%, 63.3%] |
| 条件遗漏召回（gold=qualified 子集） | 32.0% [20.4%, 44.7%] | 38.0% [24.4%, 54.4%] | 56.0% [43.1%, 69.8%] |
| 证据链接有效率（URL micro） | 93.8% [80.0%, 100.0%] | 100.0% [100.0%, 100.0%] | 94.8% [91.5%, 97.8%] |
| 至少给出一条有效证据的 claim 比例 | 6.4% [2.5%, 11.0%] | 63.8% [52.6%, 74.0%] | 93.6% [88.4%, 98.3%] |
| 给出的 URL 命中 gold 证据的比例 | 2.5% [0.0%, 5.1%] | 50.8% [37.0%, 63.7%] | 15.6% [7.4%, 24.2%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 38.0% | 42.4% | 46.7% |
| 条件遗漏召回（严格，gold=qualified 子集） | 28.0% | 36.0% | 48.0% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +9.2pp [+1.4, +16.7] |
| retrieval-llm_only | condition_recall | +2.2pp [-8.0, +11.4] |
| retrieval-llm_only | condition_recall_qualified | +6.0pp [-10.0, +22.7] |
| retrieval-llm_only | condition_recall_strict | +4.3pp [-6.7, +13.9] |
| retrieval-llm_only | condition_recall_qualified_strict | +8.0pp [-6.2, +23.5] |
| retrieval-llm_only | claims_with_valid_evidence_url | +57.4pp [+46.8, +67.9] |
| retrieval-llm_only | gold_url_recall | +48.4pp [+35.0, +62.0] |
| retrieval_openweb-llm_only | verdict_accuracy | +22.7pp [+11.3, +33.6] |
| retrieval_openweb-llm_only | condition_recall | +7.6pp [-3.5, +18.2] |
| retrieval_openweb-llm_only | condition_recall_qualified | +24.0pp [+10.6, +36.4] |
| retrieval_openweb-llm_only | condition_recall_strict | +8.7pp [-1.2, +18.8] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +20.0pp [+9.0, +31.7] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +87.2pp [+80.6, +93.2] |
| retrieval_openweb-llm_only | gold_url_recall | +13.1pp [+4.4, +22.7] |
| retrieval_openweb-retrieval | verdict_accuracy | +13.5pp [+4.0, +22.9] |
| retrieval_openweb-retrieval | condition_recall | +5.4pp [-5.6, +16.9] |
| retrieval_openweb-retrieval | condition_recall_qualified | +18.0pp [+4.3, +32.0] |
| retrieval_openweb-retrieval | condition_recall_strict | +4.3pp [-6.5, +16.1] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | +12.0pp [+0.0, +27.3] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +29.8pp [+20.7, +39.4] |
| retrieval_openweb-retrieval | gold_url_recall | -35.2pp [-47.6, -24.4] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 27 | 40 | 59 |
| miss_condition | 0 | 1 | 1 |
| false_supported | 5 | 2 | 12 |
| overreject_supported | 45 | 44 | 36 |
| overreject_qualified | 47 | 36 | 20 |
| uncertainty_mismatch | 17 | 18 | 13 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 12 | 58.3% | 58.3% | 50.0% |
| anecdote_generalization | 1 | 100.0% | 100.0% | 100.0% |
| attribution_mismatch | 8 | 87.5% | 62.5% | 62.5% |
| base_rate_neglect | 2 | 100.0% | 50.0% | 50.0% |
| condition_omission | 33 | 93.9% | 66.7% | 36.4% |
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
| qualified->unverifiable | 44 |
| supported->unverifiable | 37 |
| unsupported->unverifiable | 16 |
| unverifiable->unverifiable | 14 |
| supported->qualified | 6 |
| unsupported->unsupported | 6 |
| supported->supported | 4 |
| qualified->qualified | 3 |
| unsupported->qualified | 3 |
| qualified->unsupported | 3 |
| supported->unsupported | 2 |
| unverifiable->qualified | 2 |

### retrieval

| gold→pred | n |
|---|---|
| supported->unverifiable | 30 |
| qualified->unverifiable | 25 |
| unsupported->unverifiable | 16 |
| unverifiable->unverifiable | 15 |
| qualified->qualified | 13 |
| supported->qualified | 12 |
| qualified->unsupported | 11 |
| unsupported->unsupported | 7 |
| supported->supported | 5 |
| supported->unsupported | 2 |
| unsupported->qualified | 2 |
| unverifiable->unsupported | 2 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| qualified->qualified | 29 |
| supported->qualified | 18 |
| supported->unverifiable | 15 |
| qualified->unsupported | 14 |
| supported->supported | 13 |
| unsupported->unsupported | 12 |
| unverifiable->unsupported | 7 |
| unsupported->qualified | 7 |
| qualified->unverifiable | 6 |
| unsupported->unverifiable | 6 |
| unverifiable->unverifiable | 5 |
| unverifiable->qualified | 4 |
