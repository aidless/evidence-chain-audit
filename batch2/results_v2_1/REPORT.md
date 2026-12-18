# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-17 21:46:42
- 子主张：121 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 24.8% [17.1%, 32.8%] | 45.5% [36.2%, 55.3%] | 36.4% [29.9%, 43.0%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 61.5% [48.6%, 77.8%] | 73.1% [59.4%, 88.2%] | 65.4% [46.9%, 89.5%] |
| 条件遗漏召回（gold=qualified 子集） | 50.0% [30.8%, 66.7%] | 57.1% [33.3%, 80.0%] | 57.1% [33.3%, 88.9%] |
| 证据链接有效率（URL micro） | 88.9% [80.0%, 100.0%] | 96.9% [92.8%, 100.0%] | 96.1% [93.7%, 98.2%] |
| 至少给出一条有效证据的 claim 比例 | 5.8% [0.8%, 12.9%] | 82.6% [72.6%, 91.7%] | 95.9% [92.3%, 99.1%] |
| 给出的 URL 命中 gold 证据的比例 | 2.6% [0.0%, 7.9%] | 64.7% [54.9%, 74.4%] | 29.3% [20.7%, 39.2%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 57.7% | 65.4% | 57.7% |
| 条件遗漏召回（严格，gold=qualified 子集） | 42.9% | 50.0% | 50.0% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +20.7pp [+13.1, +28.4] |
| retrieval-llm_only | condition_recall | +11.5pp [-8.0, +28.6] |
| retrieval-llm_only | condition_recall_qualified | +7.1pp [+0.0, +23.5] |
| retrieval-llm_only | condition_recall_strict | +7.7pp [-17.1, +30.0] |
| retrieval-llm_only | condition_recall_qualified_strict | +7.1pp [-15.4, +33.3] |
| retrieval-llm_only | claims_with_valid_evidence_url | +76.9pp [+66.4, +86.1] |
| retrieval-llm_only | gold_url_recall | +62.1pp [+51.3, +73.1] |
| retrieval_openweb-llm_only | verdict_accuracy | +11.6pp [+2.7, +21.0] |
| retrieval_openweb-llm_only | condition_recall | +3.8pp [-11.1, +23.5] |
| retrieval_openweb-llm_only | condition_recall_qualified | +7.1pp [-14.3, +40.0] |
| retrieval_openweb-llm_only | condition_recall_strict | +0.0pp [-17.6, +20.0] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +7.1pp [-14.3, +36.4] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +90.1pp [+82.8, +95.8] |
| retrieval_openweb-llm_only | gold_url_recall | +26.7pp [+19.1, +36.1] |
| retrieval_openweb-retrieval | verdict_accuracy | -9.1pp [-20.0, +2.5] |
| retrieval_openweb-retrieval | condition_recall | -7.7pp [-31.7, +20.0] |
| retrieval_openweb-retrieval | condition_recall_qualified | +0.0pp [-15.4, +28.6] |
| retrieval_openweb-retrieval | condition_recall_strict | -7.7pp [-34.6, +16.7] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | +0.0pp [-20.0, +25.0] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +13.2pp [+5.1, +22.8] |
| retrieval_openweb-retrieval | gold_url_recall | -35.3pp [-46.0, -24.8] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 30 | 55 | 44 |
| miss_condition | 0 | 0 | 2 |
| false_supported | 2 | 3 | 13 |
| overreject_supported | 70 | 50 | 48 |
| overreject_qualified | 12 | 9 | 7 |
| uncertainty_mismatch | 7 | 4 | 7 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 3 | 100.0% | 33.3% | 66.7% |
| attribution_mismatch | 1 | 100.0% | 0.0% | 100.0% |
| condition_omission | 17 | 64.7% | 29.4% | 58.8% |
| definition_stretch | 2 | 100.0% | 100.0% | 100.0% |
| evidence_substitution | 2 | 100.0% | 50.0% | 100.0% |
| protocol_mismatch | 2 | 100.0% | 100.0% | 50.0% |
| unsourced | 17 | 5.9% | 29.4% | 70.6% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 65 |
| unverifiable->unverifiable | 16 |
| qualified->unverifiable | 10 |
| supported->supported | 8 |
| unsupported->unverifiable | 7 |
| unsupported->unsupported | 4 |
| supported->qualified | 3 |
| qualified->qualified | 2 |
| supported->unsupported | 2 |
| qualified->unsupported | 2 |
| unverifiable->qualified | 1 |
| unsupported->qualified | 1 |

### retrieval

| gold→pred | n |
|---|---|
| supported->supported | 28 |
| supported->unverifiable | 23 |
| supported->qualified | 22 |
| unverifiable->unverifiable | 12 |
| unsupported->unsupported | 10 |
| qualified->unverifiable | 6 |
| qualified->qualified | 5 |
| supported->unsupported | 5 |
| qualified->unsupported | 3 |
| unverifiable->qualified | 3 |
| unverifiable->unsupported | 2 |
| unsupported->unverifiable | 2 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->supported | 30 |
| supported->qualified | 26 |
| supported->unverifiable | 17 |
| unverifiable->qualified | 7 |
| unverifiable->unverifiable | 5 |
| qualified->qualified | 5 |
| supported->unsupported | 5 |
| qualified->unsupported | 5 |
| unsupported->unverifiable | 4 |
| unsupported->qualified | 4 |
| unsupported->unsupported | 4 |
| unverifiable->unsupported | 3 |
