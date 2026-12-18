# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-18 10:25:03
- 子主张：131 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 22.9% [15.2%, 31.5%] | 42.0% [33.6%, 50.4%] | 32.1% [25.2%, 38.5%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 76.0% [57.5%, 93.0%] | 86.0% [73.2%, 97.8%] | 86.0% [72.3%, 97.9%] |
| 条件遗漏召回（gold=qualified 子集） | 70.0% [48.3%, 90.3%] | 83.3% [70.0%, 96.3%] | 83.3% [65.0%, 100.0%] |
| 证据链接有效率（URL micro） | 100.0% [100.0%, 100.0%] | 97.3% [91.4%, 100.0%] | 97.4% [94.8%, 99.6%] |
| 至少给出一条有效证据的 claim 比例 | 4.6% [1.5%, 7.6%] | 79.4% [72.7%, 85.6%] | 93.9% [88.5%, 98.5%] |
| 给出的 URL 命中 gold 证据的比例 | 1.7% [0.0%, 4.1%] | 69.4% [60.3%, 78.8%] | 22.3% [15.2%, 29.9%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 70.0% | 84.0% | 78.0% |
| 条件遗漏召回（严格，gold=qualified 子集） | 66.7% | 80.0% | 76.7% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +19.1pp [+11.4, +27.3] |
| retrieval-llm_only | condition_recall | +10.0pp [+0.0, +20.0] |
| retrieval-llm_only | condition_recall_qualified | +13.3pp [+0.0, +30.0] |
| retrieval-llm_only | condition_recall_strict | +14.0pp [+3.9, +27.3] |
| retrieval-llm_only | condition_recall_qualified_strict | +13.3pp [-4.0, +31.0] |
| retrieval-llm_only | claims_with_valid_evidence_url | +74.8pp [+66.7, +82.4] |
| retrieval-llm_only | gold_url_recall | +67.8pp [+57.8, +77.7] |
| retrieval_openweb-llm_only | verdict_accuracy | +9.2pp [+0.0, +18.5] |
| retrieval_openweb-llm_only | condition_recall | +10.0pp [-1.8, +23.2] |
| retrieval_openweb-llm_only | condition_recall_qualified | +13.3pp [+0.0, +31.0] |
| retrieval_openweb-llm_only | condition_recall_strict | +8.0pp [-10.4, +27.1] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +10.0pp [-12.5, +34.5] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +89.3pp [+83.1, +95.4] |
| retrieval_openweb-llm_only | gold_url_recall | +20.7pp [+13.0, +29.0] |
| retrieval_openweb-retrieval | verdict_accuracy | -9.9pp [-19.9, +0.0] |
| retrieval_openweb-retrieval | condition_recall | +0.0pp [-9.6, +9.3] |
| retrieval_openweb-retrieval | condition_recall_qualified | +0.0pp [-13.0, +13.8] |
| retrieval_openweb-retrieval | condition_recall_strict | -6.0pp [-21.7, +8.6] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | -3.3pp [-23.3, +17.2] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +14.5pp [+6.9, +21.7] |
| retrieval_openweb-retrieval | gold_url_recall | -47.1pp [-58.1, -36.1] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 30 | 55 | 42 |
| miss_condition | 0 | 1 | 1 |
| false_supported | 2 | 2 | 9 |
| overreject_supported | 71 | 55 | 59 |
| overreject_qualified | 24 | 15 | 11 |
| uncertainty_mismatch | 4 | 3 | 9 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 7 | 57.1% | 42.9% | 57.1% |
| anecdote_generalization | 3 | 33.3% | 66.7% | 100.0% |
| attribution_mismatch | 2 | 100.0% | 50.0% | 50.0% |
| condition_omission | 19 | 84.2% | 31.6% | 63.2% |
| definition_stretch | 5 | 100.0% | 60.0% | 80.0% |
| evidence_substitution | 1 | 100.0% | 100.0% | 0.0% |
| feasibility_omission | 1 | 0.0% | 100.0% | 0.0% |
| unsourced | 18 | 27.8% | 27.8% | 55.6% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 67 |
| unverifiable->unverifiable | 23 |
| qualified->unverifiable | 22 |
| supported->supported | 4 |
| unsupported->unverifiable | 4 |
| qualified->unsupported | 2 |
| supported->unsupported | 2 |
| qualified->qualified | 2 |
| supported->qualified | 2 |
| unsupported->qualified | 1 |
| unverifiable->qualified | 1 |
| unsupported->unsupported | 1 |

### retrieval

| gold→pred | n |
|---|---|
| supported->qualified | 32 |
| supported->unverifiable | 21 |
| supported->supported | 20 |
| unverifiable->unverifiable | 19 |
| qualified->qualified | 10 |
| qualified->unverifiable | 8 |
| qualified->unsupported | 7 |
| unsupported->unsupported | 6 |
| unverifiable->unsupported | 3 |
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
| qualified->unsupported | 6 |
| qualified->unverifiable | 5 |
| unsupported->qualified | 5 |
| supported->unsupported | 4 |
| unverifiable->qualified | 4 |
| unsupported->unverifiable | 1 |
