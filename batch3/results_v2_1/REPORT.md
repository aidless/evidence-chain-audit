# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-18 09:16:00
- 子主张：131 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 22.9% [15.3%, 31.3%] | 39.7% [30.5%, 48.1%] | 32.1% [25.2%, 38.6%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 80.4% [65.0%, 93.0%] | 84.8% [71.0%, 95.9%] | 89.1% [80.0%, 97.5%] |
| 条件遗漏召回（gold=qualified 子集） | 76.9% [57.7%, 93.3%] | 80.8% [63.0%, 96.0%] | 88.5% [75.9%, 100.0%] |
| 证据链接有效率（URL micro） | 100.0% [100.0%, 100.0%] | 98.4% [95.5%, 100.0%] | 95.7% [93.2%, 98.1%] |
| 至少给出一条有效证据的 claim 比例 | 4.6% [1.5%, 7.6%] | 79.4% [72.7%, 85.6%] | 93.1% [87.1%, 97.7%] |
| 给出的 URL 命中 gold 证据的比例 | 1.7% [0.0%, 4.1%] | 69.4% [60.3%, 78.8%] | 22.3% [15.2%, 29.9%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 73.9% | 82.6% | 80.4% |
| 条件遗漏召回（严格，gold=qualified 子集） | 73.1% | 76.9% | 80.8% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +16.8pp [+8.4, +25.4] |
| retrieval-llm_only | condition_recall | +4.3pp [-5.4, +15.0] |
| retrieval-llm_only | condition_recall_qualified | +3.8pp [-12.5, +22.2] |
| retrieval-llm_only | condition_recall_strict | +8.7pp [-2.9, +22.4] |
| retrieval-llm_only | condition_recall_qualified_strict | +3.8pp [-15.8, +23.8] |
| retrieval-llm_only | claims_with_valid_evidence_url | +74.8pp [+66.4, +82.6] |
| retrieval-llm_only | gold_url_recall | +67.8pp [+57.8, +77.7] |
| retrieval_openweb-llm_only | verdict_accuracy | +9.2pp [+0.0, +19.1] |
| retrieval_openweb-llm_only | condition_recall | +8.7pp [-2.3, +21.3] |
| retrieval_openweb-llm_only | condition_recall_qualified | +11.5pp [-4.3, +28.6] |
| retrieval_openweb-llm_only | condition_recall_strict | +6.5pp [-12.5, +25.8] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +7.7pp [-18.2, +33.3] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +88.5pp [+81.8, +94.7] |
| retrieval_openweb-llm_only | gold_url_recall | +20.7pp [+13.0, +29.0] |
| retrieval_openweb-retrieval | verdict_accuracy | -7.6pp [-17.6, +3.1] |
| retrieval_openweb-retrieval | condition_recall | +4.3pp [-5.3, +15.0] |
| retrieval_openweb-retrieval | condition_recall_qualified | +7.7pp [-6.7, +21.4] |
| retrieval_openweb-retrieval | condition_recall_strict | -2.2pp [-19.1, +13.6] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | +3.8pp [-20.0, +25.0] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +13.7pp [+6.1, +20.8] |
| retrieval_openweb-retrieval | gold_url_recall | -47.1pp [-58.1, -36.1] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 30 | 52 | 42 |
| miss_condition | 0 | 1 | 1 |
| false_supported | 2 | 2 | 9 |
| overreject_supported | 72 | 56 | 60 |
| overreject_qualified | 24 | 16 | 10 |
| uncertainty_mismatch | 3 | 4 | 9 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 6 | 50.0% | 50.0% | 50.0% |
| anecdote_generalization | 3 | 33.3% | 66.7% | 100.0% |
| attribution_mismatch | 2 | 100.0% | 50.0% | 50.0% |
| condition_omission | 17 | 88.2% | 35.3% | 64.7% |
| definition_stretch | 5 | 100.0% | 60.0% | 80.0% |
| evidence_substitution | 2 | 100.0% | 100.0% | 0.0% |
| feasibility_omission | 1 | 0.0% | 100.0% | 0.0% |
| unsourced | 18 | 22.2% | 33.3% | 55.6% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 67 |
| unverifiable->unverifiable | 24 |
| qualified->unverifiable | 22 |
| supported->supported | 4 |
| unsupported->unverifiable | 3 |
| supported->qualified | 3 |
| qualified->unsupported | 2 |
| supported->unsupported | 2 |
| unsupported->qualified | 1 |
| qualified->qualified | 1 |
| unverifiable->qualified | 1 |
| unsupported->unsupported | 1 |

### retrieval

| gold→pred | n |
|---|---|
| supported->qualified | 34 |
| supported->supported | 20 |
| supported->unverifiable | 20 |
| unverifiable->unverifiable | 19 |
| qualified->unverifiable | 9 |
| qualified->qualified | 8 |
| qualified->unsupported | 7 |
| unsupported->unsupported | 5 |
| unverifiable->unsupported | 4 |
| supported->unsupported | 2 |
| unverifiable->qualified | 2 |
| qualified->supported | 1 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->qualified | 39 |
| supported->supported | 16 |
| supported->unverifiable | 16 |
| qualified->qualified | 14 |
| unverifiable->unverifiable | 12 |
| unverifiable->unsupported | 8 |
| qualified->unverifiable | 5 |
| supported->unsupported | 5 |
| unverifiable->qualified | 5 |
| qualified->unsupported | 5 |
| unsupported->qualified | 4 |
| unsupported->unverifiable | 1 |
