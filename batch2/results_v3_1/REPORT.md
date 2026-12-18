# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-17 21:47:10
- 子主张：126 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 23.8% [16.3%, 31.6%] | 45.2% [35.7%, 55.3%] | 35.7% [29.0%, 42.6%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 58.1% [47.1%, 73.7%] | 67.7% [56.0%, 83.3%] | 61.3% [47.2%, 84.2%] |
| 条件遗漏召回（gold=qualified 子集） | 47.1% [28.6%, 64.7%] | 58.8% [38.9%, 83.3%] | 52.9% [29.4%, 83.3%] |
| 证据链接有效率（URL micro） | 88.9% [80.0%, 100.0%] | 94.5% [89.7%, 98.3%] | 96.2% [94.2%, 98.3%] |
| 至少给出一条有效证据的 claim 比例 | 5.6% [0.8%, 12.2%] | 80.2% [70.2%, 89.2%] | 96.0% [92.6%, 99.2%] |
| 给出的 URL 命中 gold 证据的比例 | 2.5% [0.0%, 7.5%] | 63.6% [54.0%, 73.0%] | 28.9% [20.5%, 38.5%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 54.8% | 61.3% | 54.8% |
| 条件遗漏召回（严格，gold=qualified 子集） | 41.2% | 52.9% | 47.1% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +21.4pp [+14.3, +28.7] |
| retrieval-llm_only | condition_recall | +9.7pp [-5.0, +21.9] |
| retrieval-llm_only | condition_recall_qualified | +11.8pp [+0.0, +35.7] |
| retrieval-llm_only | condition_recall_strict | +6.5pp [-12.2, +23.5] |
| retrieval-llm_only | condition_recall_qualified_strict | +11.8pp [-10.5, +37.5] |
| retrieval-llm_only | claims_with_valid_evidence_url | +74.6pp [+65.0, +83.6] |
| retrieval-llm_only | gold_url_recall | +61.2pp [+51.2, +71.4] |
| retrieval_openweb-llm_only | verdict_accuracy | +11.9pp [+3.8, +20.8] |
| retrieval_openweb-llm_only | condition_recall | +3.2pp [-9.1, +20.0] |
| retrieval_openweb-llm_only | condition_recall_qualified | +5.9pp [-11.1, +33.3] |
| retrieval_openweb-llm_only | condition_recall_strict | +0.0pp [-15.4, +16.7] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +5.9pp [-11.8, +30.0] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +90.5pp [+83.6, +96.0] |
| retrieval_openweb-llm_only | gold_url_recall | +26.4pp [+18.6, +35.7] |
| retrieval_openweb-retrieval | verdict_accuracy | -9.5pp [-20.5, +1.7] |
| retrieval_openweb-retrieval | condition_recall | -6.5pp [-21.3, +14.3] |
| retrieval_openweb-retrieval | condition_recall_qualified | -5.9pp [-25.0, +18.2] |
| retrieval_openweb-retrieval | condition_recall_strict | -6.5pp [-23.7, +12.0] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | -5.9pp [-30.8, +15.8] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +15.9pp [+8.1, +25.0] |
| retrieval_openweb-retrieval | gold_url_recall | -34.7pp [-44.7, -25.0] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 30 | 57 | 45 |
| miss_condition | 0 | 0 | 2 |
| false_supported | 2 | 3 | 13 |
| overreject_supported | 70 | 50 | 48 |
| overreject_qualified | 15 | 11 | 9 |
| uncertainty_mismatch | 9 | 5 | 9 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 3 | 100.0% | 33.3% | 66.7% |
| attribution_mismatch | 2 | 100.0% | 0.0% | 100.0% |
| condition_omission | 20 | 70.0% | 35.0% | 60.0% |
| definition_stretch | 2 | 100.0% | 100.0% | 100.0% |
| evidence_substitution | 3 | 100.0% | 66.7% | 100.0% |
| protocol_mismatch | 2 | 100.0% | 100.0% | 50.0% |
| unsourced | 17 | 5.9% | 29.4% | 70.6% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 65 |
| unverifiable->unverifiable | 16 |
| qualified->unverifiable | 11 |
| unsupported->unverifiable | 9 |
| supported->supported | 8 |
| unsupported->unsupported | 4 |
| qualified->unsupported | 4 |
| supported->qualified | 3 |
| qualified->qualified | 2 |
| supported->unsupported | 2 |
| unverifiable->qualified | 1 |
| unsupported->qualified | 1 |

### retrieval

| gold→pred | n |
|---|---|
| supported->supported | 28 |
| supported->unverifiable | 23 |
| supported->qualified | 22 |
| unverifiable->unverifiable | 12 |
| unsupported->unsupported | 11 |
| qualified->unverifiable | 8 |
| qualified->qualified | 6 |
| supported->unsupported | 5 |
| qualified->unsupported | 3 |
| unverifiable->qualified | 3 |
| unsupported->unverifiable | 3 |
| unverifiable->unsupported | 2 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->supported | 30 |
| supported->qualified | 26 |
| supported->unverifiable | 17 |
| unverifiable->qualified | 7 |
| qualified->unsupported | 7 |
| qualified->qualified | 6 |
| unsupported->unverifiable | 6 |
| unverifiable->unverifiable | 5 |
| supported->unsupported | 5 |
| unsupported->qualified | 4 |
| unsupported->unsupported | 4 |
| unverifiable->unsupported | 3 |
