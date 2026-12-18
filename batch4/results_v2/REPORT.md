# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-18 10:27:42
- 子主张：132 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 23.5% [14.4%, 32.6%] | 48.5% [37.1%, 59.9%] | 44.7% [35.6%, 53.8%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 59.7% [39.3%, 81.0%] | 69.4% [54.3%, 84.6%] | 64.5% [49.1%, 83.3%] |
| 条件遗漏召回（gold=qualified 子集） | 48.3% [25.0%, 73.9%] | 62.1% [42.3%, 81.8%] | 58.6% [38.7%, 79.2%] |
| 证据链接有效率（URL micro） | 100.0% [100.0%, 100.0%] | 100.0% [100.0%, 100.0%] | 94.1% [90.9%, 97.2%] |
| 至少给出一条有效证据的 claim 比例 | 2.3% [0.0%, 4.5%] | 79.5% [72.0%, 87.1%] | 97.0% [93.9%, 99.2%] |
| 给出的 URL 命中 gold 证据的比例 | 0.0% [0.0%, 0.0%] | 75.0% [64.9%, 84.7%] | 24.2% [15.1%, 33.6%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 53.2% | 61.3% | 48.4% |
| 条件遗漏召回（严格，gold=qualified 子集） | 44.8% | 62.1% | 48.3% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +25.0pp [+14.4, +36.4] |
| retrieval-llm_only | condition_recall | +9.7pp [-1.4, +19.6] |
| retrieval-llm_only | condition_recall_qualified | +13.8pp [-5.3, +32.4] |
| retrieval-llm_only | condition_recall_strict | +8.1pp [-1.8, +16.7] |
| retrieval-llm_only | condition_recall_qualified_strict | +17.2pp [-3.6, +34.4] |
| retrieval-llm_only | claims_with_valid_evidence_url | +77.3pp [+68.9, +85.6] |
| retrieval-llm_only | gold_url_recall | +75.0pp [+65.5, +84.2] |
| retrieval_openweb-llm_only | verdict_accuracy | +21.2pp [+9.8, +32.6] |
| retrieval_openweb-llm_only | condition_recall | +4.8pp [-4.1, +14.1] |
| retrieval_openweb-llm_only | condition_recall_qualified | +10.3pp [-6.2, +25.7] |
| retrieval_openweb-llm_only | condition_recall_strict | -4.8pp [-17.5, +7.1] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +3.4pp [-12.9, +17.9] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +94.7pp [+90.9, +97.7] |
| retrieval_openweb-llm_only | gold_url_recall | +24.2pp [+15.1, +33.1] |
| retrieval_openweb-retrieval | verdict_accuracy | -3.8pp [-15.2, +6.8] |
| retrieval_openweb-retrieval | condition_recall | -4.8pp [-11.9, +3.0] |
| retrieval_openweb-retrieval | condition_recall_qualified | -3.4pp [-15.0, +9.1] |
| retrieval_openweb-retrieval | condition_recall_strict | -12.9pp [-25.7, -1.9] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | -13.8pp [-29.2, +3.7] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +17.4pp [+9.1, +25.8] |
| retrieval_openweb-retrieval | gold_url_recall | -50.8pp [-60.7, -40.7] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 31 | 64 | 59 |
| miss_condition | 0 | 2 | 3 |
| false_supported | 1 | 3 | 17 |
| overreject_supported | 76 | 49 | 43 |
| overreject_qualified | 20 | 11 | 7 |
| uncertainty_mismatch | 4 | 3 | 3 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 10 | 70.0% | 40.0% | 40.0% |
| anecdote_generalization | 1 | 100.0% | 100.0% | 100.0% |
| attribution_mismatch | 1 | 100.0% | 100.0% | 100.0% |
| condition_omission | 16 | 93.8% | 68.8% | 43.8% |
| definition_stretch | 2 | 100.0% | 0.0% | 0.0% |
| evidence_substitution | 9 | 55.6% | 44.4% | 66.7% |
| feasibility_omission | 1 | 100.0% | 100.0% | 100.0% |
| temporal_misrepresentation | 1 | 100.0% | 0.0% | 100.0% |
| unsourced | 21 | 9.5% | 19.0% | 57.1% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 66 |
| unverifiable->unverifiable | 26 |
| qualified->unverifiable | 17 |
| supported->qualified | 6 |
| supported->unsupported | 4 |
| qualified->unsupported | 3 |
| supported->supported | 3 |
| unsupported->unverifiable | 3 |
| unverifiable->unsupported | 1 |
| unverifiable->qualified | 1 |
| qualified->qualified | 1 |
| unsupported->unsupported | 1 |

### retrieval

| gold→pred | n |
|---|---|
| supported->supported | 30 |
| supported->qualified | 25 |
| unverifiable->unverifiable | 24 |
| supported->unverifiable | 20 |
| qualified->qualified | 8 |
| qualified->unverifiable | 7 |
| qualified->unsupported | 4 |
| supported->unsupported | 4 |
| unverifiable->unsupported | 2 |
| qualified->supported | 2 |
| unsupported->unsupported | 2 |
| unverifiable->qualified | 1 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->supported | 36 |
| supported->qualified | 36 |
| qualified->qualified | 11 |
| unverifiable->unverifiable | 10 |
| unverifiable->qualified | 9 |
| unverifiable->supported | 6 |
| qualified->unsupported | 4 |
| supported->unverifiable | 4 |
| unverifiable->unsupported | 3 |
| supported->unsupported | 3 |
| qualified->unverifiable | 3 |
| qualified->supported | 3 |
