# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-18 11:39:08
- 子主张：132 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 23.5% [12.9%, 34.8%] | 47.0% [36.4%, 56.8%] | 45.5% [35.6%, 56.1%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 63.2% [41.7%, 84.3%] | 71.9% [55.7%, 88.2%] | 68.4% [51.6%, 86.8%] |
| 条件遗漏召回（gold=qualified 子集） | 60.9% [33.3%, 84.2%] | 73.9% [56.0%, 89.5%] | 73.9% [52.9%, 92.0%] |
| 证据链接有效率（URL micro） | 100.0% [100.0%, 100.0%] | 100.0% [100.0%, 100.0%] | 94.1% [90.9%, 97.2%] |
| 至少给出一条有效证据的 claim 比例 | 2.3% [0.0%, 4.5%] | 79.5% [72.0%, 87.1%] | 97.0% [93.9%, 99.2%] |
| 给出的 URL 命中 gold 证据的比例 | 0.0% [0.0%, 0.0%] | 75.0% [64.9%, 84.7%] | 24.2% [15.1%, 33.6%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 56.1% | 63.2% | 50.9% |
| 条件遗漏召回（严格，gold=qualified 子集） | 52.2% | 73.9% | 60.9% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +23.5pp [+12.9, +34.8] |
| retrieval-llm_only | condition_recall | +8.8pp [-1.7, +18.2] |
| retrieval-llm_only | condition_recall_qualified | +13.0pp [-7.1, +35.7] |
| retrieval-llm_only | condition_recall_strict | +7.0pp [-3.5, +16.9] |
| retrieval-llm_only | condition_recall_qualified_strict | +21.7pp [+0.0, +41.2] |
| retrieval-llm_only | claims_with_valid_evidence_url | +77.3pp [+68.9, +85.6] |
| retrieval-llm_only | gold_url_recall | +75.0pp [+65.5, +84.2] |
| retrieval_openweb-llm_only | verdict_accuracy | +22.0pp [+7.6, +36.4] |
| retrieval_openweb-llm_only | condition_recall | +5.3pp [-4.4, +15.2] |
| retrieval_openweb-llm_only | condition_recall_qualified | +13.0pp [-7.4, +37.5] |
| retrieval_openweb-llm_only | condition_recall_strict | -5.3pp [-20.4, +7.7] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +8.7pp [-14.3, +26.3] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +94.7pp [+90.9, +97.7] |
| retrieval_openweb-llm_only | gold_url_recall | +24.2pp [+15.1, +33.1] |
| retrieval_openweb-retrieval | verdict_accuracy | -1.5pp [-13.6, +9.8] |
| retrieval_openweb-retrieval | condition_recall | -3.5pp [-9.6, +3.7] |
| retrieval_openweb-retrieval | condition_recall_qualified | +0.0pp [-16.7, +17.6] |
| retrieval_openweb-retrieval | condition_recall_strict | -12.3pp [-25.5, -1.8] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | -13.0pp [-30.4, +5.3] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +17.4pp [+9.1, +25.8] |
| retrieval_openweb-retrieval | gold_url_recall | -50.8pp [-60.7, -40.7] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 31 | 62 | 60 |
| miss_condition | 0 | 0 | 1 |
| false_supported | 1 | 4 | 18 |
| overreject_supported | 78 | 50 | 44 |
| overreject_qualified | 17 | 12 | 7 |
| uncertainty_mismatch | 5 | 4 | 2 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 10 | 60.0% | 40.0% | 50.0% |
| anecdote_generalization | 1 | 100.0% | 100.0% | 100.0% |
| attribution_mismatch | 1 | 100.0% | 100.0% | 100.0% |
| condition_omission | 15 | 86.7% | 73.3% | 53.3% |
| definition_stretch | 2 | 100.0% | 0.0% | 0.0% |
| evidence_substitution | 8 | 62.5% | 50.0% | 50.0% |
| feasibility_omission | 1 | 100.0% | 100.0% | 100.0% |
| unsourced | 22 | 13.6% | 22.7% | 54.5% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 68 |
| unverifiable->unverifiable | 26 |
| qualified->unverifiable | 14 |
| supported->qualified | 6 |
| supported->unsupported | 4 |
| unsupported->unverifiable | 4 |
| qualified->unsupported | 3 |
| supported->supported | 3 |
| unverifiable->unsupported | 1 |
| unverifiable->qualified | 1 |
| qualified->qualified | 1 |
| unsupported->unsupported | 1 |

### retrieval

| gold→pred | n |
|---|---|
| supported->supported | 31 |
| supported->qualified | 27 |
| unverifiable->unverifiable | 23 |
| supported->unverifiable | 19 |
| qualified->unverifiable | 8 |
| qualified->qualified | 6 |
| qualified->unsupported | 4 |
| supported->unsupported | 4 |
| unverifiable->unsupported | 2 |
| unsupported->unverifiable | 2 |
| unverifiable->supported | 2 |
| unsupported->unsupported | 2 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->supported | 37 |
| supported->qualified | 37 |
| unverifiable->unverifiable | 10 |
| qualified->qualified | 10 |
| unverifiable->qualified | 9 |
| unverifiable->supported | 7 |
| qualified->unsupported | 4 |
| supported->unverifiable | 4 |
| supported->unsupported | 3 |
| qualified->unverifiable | 3 |
| unsupported->unsupported | 3 |
| unverifiable->unsupported | 2 |
