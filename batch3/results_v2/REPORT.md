# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-18 09:06:17
- 子主张：131 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 22.1% [14.5%, 30.2%] | 42.7% [34.4%, 50.8%] | 37.4% [30.3%, 43.9%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 77.2% [61.7%, 91.5%] | 80.7% [66.1%, 93.2%] | 87.7% [76.3%, 97.8%] |
| 条件遗漏召回（gold=qualified 子集） | 70.0% [52.1%, 87.5%] | 75.0% [59.0%, 90.5%] | 82.5% [67.4%, 96.5%] |
| 证据链接有效率（URL micro） | 100.0% [100.0%, 100.0%] | 98.4% [95.5%, 100.0%] | 95.7% [93.2%, 98.1%] |
| 至少给出一条有效证据的 claim 比例 | 4.6% [1.5%, 7.6%] | 79.4% [72.7%, 85.6%] | 93.1% [87.1%, 97.7%] |
| 给出的 URL 命中 gold 证据的比例 | 1.7% [0.0%, 4.1%] | 69.4% [60.3%, 78.8%] | 22.3% [15.2%, 29.9%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 68.4% | 77.2% | 78.9% |
| 条件遗漏召回（严格，gold=qualified 子集） | 62.5% | 70.0% | 75.0% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +20.6pp [+12.2, +29.5] |
| retrieval-llm_only | condition_recall | +3.5pp [-4.9, +11.9] |
| retrieval-llm_only | condition_recall_qualified | +5.0pp [-6.8, +17.8] |
| retrieval-llm_only | condition_recall_strict | +8.8pp [-3.3, +21.9] |
| retrieval-llm_only | condition_recall_qualified_strict | +7.5pp [-8.7, +25.0] |
| retrieval-llm_only | claims_with_valid_evidence_url | +74.8pp [+66.4, +82.6] |
| retrieval-llm_only | gold_url_recall | +67.8pp [+57.8, +77.7] |
| retrieval_openweb-llm_only | verdict_accuracy | +15.3pp [+5.3, +25.8] |
| retrieval_openweb-llm_only | condition_recall | +10.5pp [+0.0, +22.6] |
| retrieval_openweb-llm_only | condition_recall_qualified | +12.5pp [+0.0, +27.0] |
| retrieval_openweb-llm_only | condition_recall_strict | +10.5pp [-6.1, +28.3] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +12.5pp [-9.4, +34.7] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +88.5pp [+81.8, +94.7] |
| retrieval_openweb-llm_only | gold_url_recall | +20.7pp [+13.0, +29.0] |
| retrieval_openweb-retrieval | verdict_accuracy | -5.3pp [-16.0, +5.3] |
| retrieval_openweb-retrieval | condition_recall | +7.0pp [-2.0, +17.9] |
| retrieval_openweb-retrieval | condition_recall_qualified | +7.5pp [-4.4, +20.0] |
| retrieval_openweb-retrieval | condition_recall_strict | +1.8pp [-12.2, +15.1] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | +5.0pp [-15.0, +23.1] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +13.7pp [+6.1, +20.8] |
| retrieval_openweb-retrieval | gold_url_recall | -47.1pp [-58.1, -36.1] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 29 | 56 | 49 |
| miss_condition | 0 | 2 | 1 |
| false_supported | 3 | 1 | 9 |
| overreject_supported | 63 | 48 | 52 |
| overreject_qualified | 35 | 19 | 13 |
| uncertainty_mismatch | 1 | 5 | 7 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 6 | 83.3% | 83.3% | 16.7% |
| anecdote_generalization | 3 | 33.3% | 66.7% | 100.0% |
| attribution_mismatch | 2 | 100.0% | 50.0% | 50.0% |
| condition_omission | 24 | 95.8% | 45.8% | 37.5% |
| definition_stretch | 5 | 100.0% | 60.0% | 80.0% |
| evidence_substitution | 2 | 100.0% | 100.0% | 0.0% |
| feasibility_omission | 2 | 100.0% | 50.0% | 50.0% |
| unsourced | 19 | 21.1% | 26.3% | 63.2% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 59 |
| qualified->unverifiable | 32 |
| unverifiable->unverifiable | 24 |
| supported->supported | 4 |
| qualified->unsupported | 3 |
| supported->unsupported | 2 |
| supported->qualified | 2 |
| unverifiable->qualified | 2 |
| unsupported->qualified | 1 |
| qualified->qualified | 1 |
| unsupported->unverifiable | 1 |

### retrieval

| gold→pred | n |
|---|---|
| supported->qualified | 28 |
| unverifiable->unverifiable | 21 |
| supported->supported | 19 |
| supported->unverifiable | 19 |
| qualified->qualified | 15 |
| qualified->unsupported | 12 |
| qualified->unverifiable | 7 |
| unverifiable->unsupported | 4 |
| qualified->supported | 2 |
| supported->unsupported | 1 |
| unsupported->unsupported | 1 |
| unsupported->unverifiable | 1 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->qualified | 32 |
| qualified->qualified | 22 |
| supported->supported | 15 |
| supported->unverifiable | 15 |
| unverifiable->unverifiable | 11 |
| qualified->unverifiable | 8 |
| unverifiable->qualified | 7 |
| unverifiable->unsupported | 7 |
| supported->unsupported | 5 |
| qualified->unsupported | 5 |
| unsupported->qualified | 1 |
| unsupported->unsupported | 1 |
