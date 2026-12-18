# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-17 23:57:00
- 子主张：131 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 24.4% [15.2%, 35.6%] | 45.8% [37.7%, 54.6%] | 38.9% [30.8%, 46.5%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 78.0% [62.3%, 91.9%] | 86.4% [74.6%, 96.4%] | 88.1% [77.0%, 97.9%] |
| 条件遗漏召回（gold=qualified 子集） | 69.2% [50.0%, 86.8%] | 79.5% [64.1%, 94.3%] | 82.1% [66.7%, 96.3%] |
| 证据链接有效率（URL micro） | 100.0% [100.0%, 100.0%] | 94.6% [86.5%, 100.0%] | 96.2% [93.0%, 98.7%] |
| 至少给出一条有效证据的 claim 比例 | 4.6% [1.5%, 7.6%] | 78.6% [68.7%, 87.1%] | 94.7% [91.5%, 97.7%] |
| 给出的 URL 命中 gold 证据的比例 | 1.7% [0.0%, 4.3%] | 66.9% [57.4%, 76.4%] | 22.9% [15.9%, 30.5%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 69.5% | 83.1% | 79.7% |
| 条件遗漏召回（严格，gold=qualified 子集） | 61.5% | 76.9% | 74.4% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +21.4pp [+12.3, +30.3] |
| retrieval-llm_only | condition_recall | +8.5pp [-2.9, +18.8] |
| retrieval-llm_only | condition_recall_qualified | +10.3pp [-5.7, +25.6] |
| retrieval-llm_only | condition_recall_strict | +13.6pp [-1.6, +27.4] |
| retrieval-llm_only | condition_recall_qualified_strict | +15.4pp [-3.5, +32.4] |
| retrieval-llm_only | claims_with_valid_evidence_url | +74.0pp [+63.4, +83.3] |
| retrieval-llm_only | gold_url_recall | +65.3pp [+55.1, +75.2] |
| retrieval_openweb-llm_only | verdict_accuracy | +14.5pp [+4.6, +25.2] |
| retrieval_openweb-llm_only | condition_recall | +10.2pp [+0.0, +22.0] |
| retrieval_openweb-llm_only | condition_recall_qualified | +12.8pp [+0.0, +27.8] |
| retrieval_openweb-llm_only | condition_recall_strict | +10.2pp [-5.9, +28.1] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +12.8pp [-9.7, +35.7] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +90.1pp [+84.9, +94.7] |
| retrieval_openweb-llm_only | gold_url_recall | +21.2pp [+13.3, +29.5] |
| retrieval_openweb-retrieval | verdict_accuracy | -6.9pp [-17.6, +3.8] |
| retrieval_openweb-retrieval | condition_recall | +1.7pp [-7.7, +12.9] |
| retrieval_openweb-retrieval | condition_recall_qualified | +2.6pp [-11.6, +18.6] |
| retrieval_openweb-retrieval | condition_recall_strict | -3.4pp [-16.7, +10.0] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | -2.6pp [-22.2, +17.9] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +16.0pp [+9.2, +24.4] |
| retrieval_openweb-retrieval | gold_url_recall | -44.1pp [-55.2, -32.0] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 32 | 60 | 51 |
| miss_condition | 0 | 2 | 1 |
| false_supported | 3 | 2 | 9 |
| overreject_supported | 61 | 49 | 51 |
| overreject_qualified | 34 | 15 | 12 |
| uncertainty_mismatch | 1 | 3 | 7 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 6 | 83.3% | 66.7% | 16.7% |
| anecdote_generalization | 3 | 33.3% | 33.3% | 100.0% |
| attribution_mismatch | 2 | 100.0% | 0.0% | 50.0% |
| condition_omission | 23 | 95.7% | 34.8% | 34.8% |
| definition_stretch | 5 | 100.0% | 60.0% | 80.0% |
| evidence_substitution | 2 | 100.0% | 100.0% | 0.0% |
| feasibility_omission | 2 | 100.0% | 50.0% | 50.0% |
| unsourced | 22 | 18.2% | 18.2% | 54.5% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 57 |
| qualified->unverifiable | 31 |
| unverifiable->unverifiable | 27 |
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
| unverifiable->unverifiable | 24 |
| qualified->qualified | 18 |
| supported->supported | 16 |
| supported->unverifiable | 15 |
| qualified->unsupported | 10 |
| supported->unsupported | 6 |
| qualified->unverifiable | 5 |
| unverifiable->unsupported | 3 |
| qualified->supported | 2 |
| unsupported->unsupported | 2 |
| unverifiable->qualified | 2 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->qualified | 32 |
| qualified->qualified | 22 |
| supported->supported | 14 |
| supported->unverifiable | 14 |
| unverifiable->unverifiable | 14 |
| qualified->unverifiable | 7 |
| unverifiable->qualified | 7 |
| unverifiable->unsupported | 7 |
| supported->unsupported | 5 |
| qualified->unsupported | 5 |
| unsupported->qualified | 1 |
| unsupported->unsupported | 1 |
