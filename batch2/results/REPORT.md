# 证据链审计 baseline 结果（v0）

- 生成时间：2026-12-17 19:35:22
- 子主张：106 条 / 推文：22 条
- 模型：opencode-go/deepseek-v4.1-flash（各臂相同）；端点 local gateway
- CI：按推文聚类 bootstrap 2000 次，95% 百分位区间

## 主表

| 指标 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| verdict 准确率（4 类） | 24.5% [16.4%, 32.7%] | 40.6% [32.4%, 50.0%] | 36.8% [27.7%, 45.6%] |
| 条件遗漏召回（gold 有条件的 claim，micro） | 18.2% [0.0%, 33.3%] | 63.6% [30.0%, 87.5%] | 45.5% [20.0%, 80.0%] |
| 条件遗漏召回（gold=qualified 子集） | 22.2% [0.0%, 37.5%] | 55.6% [20.0%, 80.0%] | 55.6% [30.0%, 100.0%] |
| 证据链接有效率（URL micro） | 88.9% [80.0%, 100.0%] | 95.1% [88.4%, 100.0%] | 97.0% [94.1%, 99.0%] |
| 至少给出一条有效证据的 claim 比例 | 6.6% [0.9%, 14.9%] | 85.8% [77.4%, 93.7%] | 95.3% [91.3%, 99.0%] |
| 给出的 URL 命中 gold 证据的比例 | 3.0% [0.0%, 9.1%] | 66.3% [56.7%, 76.0%] | 29.7% [20.6%, 40.0%] |
| 条件遗漏召回（严格：只看 omitted_conditions 字段） | 18.2% | 54.5% | 36.4% |
| 条件遗漏召回（严格，gold=qualified 子集） | 22.2% | 44.4% | 44.4% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |

## 配对差（同一批重采样推文，95% CI）

| 对比 | 指标 | Δ [95% CI] |
|---|---|---|
| retrieval-llm_only | verdict_accuracy | +16.0pp [+9.1, +23.6] |
| retrieval-llm_only | condition_recall | +45.5pp [+12.5, +81.8] |
| retrieval-llm_only | condition_recall_qualified | +33.3pp [+0.0, +70.0] |
| retrieval-llm_only | condition_recall_strict | +36.4pp [+0.0, +80.0] |
| retrieval-llm_only | condition_recall_qualified_strict | +22.2pp [+0.0, +66.7] |
| retrieval-llm_only | claims_with_valid_evidence_url | +79.2pp [+69.2, +88.3] |
| retrieval-llm_only | gold_url_recall | +63.4pp [+53.4, +74.0] |
| retrieval_openweb-llm_only | verdict_accuracy | +12.3pp [+0.9, +23.4] |
| retrieval_openweb-llm_only | condition_recall | +27.3pp [+0.0, +71.4] |
| retrieval_openweb-llm_only | condition_recall_qualified | +33.3pp [+0.0, +100.0] |
| retrieval_openweb-llm_only | condition_recall_strict | +18.2pp [+0.0, +50.0] |
| retrieval_openweb-llm_only | condition_recall_qualified_strict | +22.2pp [+0.0, +66.7] |
| retrieval_openweb-llm_only | claims_with_valid_evidence_url | +88.7pp [+80.2, +95.2] |
| retrieval_openweb-llm_only | gold_url_recall | +26.7pp [+19.0, +35.7] |
| retrieval_openweb-retrieval | verdict_accuracy | -3.8pp [-16.0, +8.9] |
| retrieval_openweb-retrieval | condition_recall | -18.2pp [-54.5, +33.3] |
| retrieval_openweb-retrieval | condition_recall_qualified | +0.0pp [-25.0, +50.0] |
| retrieval_openweb-retrieval | condition_recall_strict | -18.2pp [-66.7, +27.3] |
| retrieval_openweb-retrieval | condition_recall_qualified_strict | +0.0pp [-37.5, +37.5] |
| retrieval_openweb-retrieval | claims_with_valid_evidence_url | +9.4pp [+2.7, +17.8] |
| retrieval_openweb-retrieval | gold_url_recall | -36.6pp [-46.9, -26.5] |

## 误判类别统计（按 claim 数）

| 类别 | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|
| correct | 26 | 43 | 39 |
| miss_condition | 0 | 0 | 2 |
| false_supported | 1 | 3 | 10 |
| overreject_supported | 70 | 52 | 48 |
| overreject_qualified | 7 | 6 | 3 |
| uncertainty_mismatch | 2 | 2 | 4 |
| other | 0 | 0 | 0 |

## 各放大类型的漏判率（pred verdict != gold，按 claim）

| 放大类型 | n | 纯 LLM（无检索） | 检索到一手来源（冻结语料库 BM25） | 开放网络检索（Exa + web_fetch） |
|---|---|---|---|---|
| absolute_overclaim | 2 | 100.0% | 0.0% | 100.0% |
| attribution_mismatch | 1 | 100.0% | 0.0% | 100.0% |
| condition_omission | 5 | 60.0% | 40.0% | 40.0% |
| definition_stretch | 2 | 100.0% | 100.0% | 100.0% |
| evidence_substitution | 1 | 100.0% | 100.0% | 100.0% |
| protocol_mismatch | 1 | 100.0% | 100.0% | 0.0% |
| unsourced | 17 | 5.9% | 29.4% | 70.6% |

## verdict 混淆（gold→pred）

### llm_only

| gold→pred | n |
|---|---|
| supported->unverifiable | 65 |
| unverifiable->unverifiable | 16 |
| supported->supported | 8 |
| qualified->unverifiable | 7 |
| supported->qualified | 3 |
| qualified->qualified | 2 |
| supported->unsupported | 2 |
| unsupported->unverifiable | 2 |
| unverifiable->qualified | 1 |

### retrieval

| gold→pred | n |
|---|---|
| supported->supported | 26 |
| supported->qualified | 25 |
| supported->unverifiable | 22 |
| unverifiable->unverifiable | 12 |
| supported->unsupported | 5 |
| qualified->unverifiable | 5 |
| qualified->qualified | 3 |
| unverifiable->qualified | 3 |
| unverifiable->unsupported | 2 |
| unsupported->unsupported | 2 |
| qualified->unsupported | 1 |

### retrieval_openweb

| gold→pred | n |
|---|---|
| supported->supported | 30 |
| supported->qualified | 26 |
| supported->unverifiable | 17 |
| unverifiable->qualified | 7 |
| unverifiable->unverifiable | 5 |
| supported->unsupported | 5 |
| qualified->qualified | 4 |
| unverifiable->unsupported | 3 |
| qualified->supported | 2 |
| qualified->unsupported | 2 |
| unverifiable->supported | 2 |
| qualified->unverifiable | 1 |
