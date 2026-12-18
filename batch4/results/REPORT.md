# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-18 09:57:18
- 子主张：132 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 23.5% [14.4%, 32.6%] | 47.0% [35.6%, 58.3%] | 44.7% [37.1%, 52.3%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 58.2% [40.0%, 77.8%] | 67.2% [53.7%, 81.2%] | 65.7% [51.4%, 83.0%] |
| 条件遗漏召回（gold=qualified 子集） | 47.1% [27.6%, 69.6%] | 58.8% [43.3%, 75.0%] | 61.8% [44.4%, 79.3%] |
| 证据链接有效率（URL micro） | 100.0% [100.0%, 100.0%] | 100.0% [100.0%, 100.0%] | 94.1% [90.9%, 97.2%] |
| 至少给出一条有效证据的 claim 比例 | 2.3% [0.0%, 4.5%] | 79.5% [72.0%, 87.1%] | 97.0% [93.9%, 99.2%] |
| 给出的 URL 命中 gold 证据的比例 | 0.0% [0.0%, 0.0%] | 75.0% [64.9%, 84.7%] | 24.2% [15.1%, 33.6%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 52.2% | 58.2% | 47.8% |
| 条件遗漏召回（严格，gold=qualified 子集） | 44.1% | 55.9% | 47.1% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +23.5pp [+13.6, +33.3] |
| retrieval-llm_only | condition_recall | +9.0pp [-1.9, +18.8] |
| retrieval-llm_only | condition_recall_qualified | +11.8pp [-6.9, +28.6] |
| retrieval-llm_only | condition_recall_strict | +6.0pp [-5.0, +15.1] |
| retrieval-llm_only | condition_recall_qualified_strict | +11.8pp [-10.3, +29.0] |
| retrieval-llm_only | claims_with_valid_evidence_url | +77.3pp [+68.9, +85.6] |
| retrieval-llm_only | gold_url_recall | +75.0pp [+65.5, +84.2] |
| retrieval_openweb-llm_only | verdict_accuracy | +21.2pp [+10.6, +31.8] |
| retrieval_openweb-llm_only | condition_recall | +7.5pp [-1.9, +17.5] |
| retrieval_openweb-llm_only | condition_recall_qualified | +14.7pp [+0.0, +28.6] |
| retrieval_openweb-llm_only | condition_recall_strict | -4.5pp [-17.0, +7.4] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +2.9pp [-14.3, +16.7] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +94.7pp [+90.9, +97.7] |
| retrieval_openweb-llm_only | gold_url_recall | +24.2pp [+15.1, +33.1] |
| retrieval_openweb-retrieval | verdict_accuracy | -2.3pp [-12.1, +7.6] |
| retrieval_openweb-retrieval | condition_recall | -1.5pp [-9.4, +7.9] |
| retrieval_openweb-retrieval | condition_recall_qualified | +2.9pp [-10.3, +16.1] |
| retrieval_openweb-retrieval | condition_recall_strict | -10.4pp [-22.5, +0.0] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | -8.8pp [-24.3, +8.0] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +17.4pp [+9.1, +25.8] |
| retrieval_openweb-retrieval | gold_url_recall | -50.8pp [-60.7, -40.7] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 31 | 62 | 59 |
| miss_condition | 0 | 4 | 5 |
| false_supported | 1 | 3 | 17 |
| overreject_supported | 71 | 46 | 40 |
| overreject_qualified | 25 | 14 | 8 |
| uncertainty_mismatch | 4 | 3 | 3 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 10 | 70.0% | 40.0% | 40.0% |
| anecdote_generalization | 1 | 100.0% | 100.0% | 100.0% |
| attribution_mismatch | 1 | 100.0% | 100.0% | 100.0% |
| condition_omission | 22 | 95.5% | 72.7% | 45.5% |
| definition_stretch | 2 | 100.0% | 50.0% | 0.0% |
| evidence_substitution | 9 | 55.6% | 44.4% | 66.7% |
| feasibility_omission | 1 | 100.0% | 100.0% | 100.0% |
| temporal_misrepresentation | 1 | 100.0% | 0.0% | 100.0% |
| unsourced | 21 | 9.5% | 19.0% | 57.1% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 61 |
| unverifiable->unverifiable | 26 |
| qualified->unverifiable | 22 |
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
| supported->supported | 28 |
| supported->qualified | 25 |
| unverifiable->unverifiable | 24 |
| supported->unverifiable | 17 |
| qualified->unverifiable | 10 |
| qualified->qualified | 8 |
| qualified->unsupported | 4 |
| qualified->supported | 4 |
| supported->unsupported | 4 |
| unverifiable->unsupported | 2 |
| unsupported->unsupported | 2 |
| unverifiable->qualified | 1 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->supported | 34 |
| supported->qualified | 34 |
| qualified->qualified | 13 |
| unverifiable->unverifiable | 10 |
| unverifiable->qualified | 9 |
| unverifiable->supported | 6 |
| qualified->unsupported | 5 |
| qualified->supported | 5 |
| supported->unverifiable | 4 |
| unverifiable->unsupported | 3 |
| qualified->unverifiable | 3 |
| supported->unsupported | 2 |
