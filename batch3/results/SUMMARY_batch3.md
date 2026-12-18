# Batch-3 结果：第三批 22 推文 / 131 条 gold 子主张

- 生成时间：2026-12-17 23:58（Asia/Shanghai）
- 数据：`claims_batch3.jsonl`（sha256 `ae3a351aa3023bd8f5d890a9c2623e419e04183a7d63679cc20648c5c0bbf01c`）
- gold：131 条 / 22 推文，supported 65 / qualified 35 / unverifiable 29 / unsupported 2（多数类基线 **49.6%**）；带条件 55 条（59 项条件）；13 条无 evidence（tweet 6 的 6 条因检索结果不相关全部 unverifiable，另 2 条截图描述、4 条截断句等）。
- 模型：`opencode-go/deepseek-v4.1-flash`；三臂 131/131 有效（0 parse_fail）。检索：BM25 冻结语料 47 docs（`corpus_batch3.jsonl`）、openweb parallel 131 条（0 error，全部 engine=parallel）。

## 主表

| 指标 | llm_only | retrieval（BM25） | retrieval_openweb |
|---|---|---|---|
| verdict 准确率（4 类） | 24.4% [15.2,35.6] | **45.8%** [37.7,54.6] | 38.9% [30.8,46.5] |
| balanced accuracy | 0.255 | **0.647** | 0.457 |
| 至少一条有效证据的 claim 比例 | 4.6% | 78.6% | 94.7% |
| 给出的 URL 命中 gold 证据的比例 | 1.7% | 66.9% | 22.9% |
| 证据链接有效率 | 100.0% | 94.6% | 96.2% |
| 条件遗漏召回（micro，关键词口径） | 78.0% | 86.4% | 88.1% |
| 多数类基线 | 49.6%（0.250 balanced） | | |

配对差（按推文聚类 bootstrap 2000 次，95% CI）：
- retrieval − llm_only：**+21.4pp [+12.3, +30.3]**（显著）
- retrieval_openweb − llm_only：**+14.5pp [+4.6, +25.2]**（显著）
- retrieval_openweb − retrieval：**−6.9pp [−17.6, +3.8]**（不显著）

误判类别：overreject_supported 61 / 49 / 51（llm/retrieval/openweb）；false_supported 3 / 2 / 9；overreject_qualified 34 / 15 / 12。

## 与 v0、batch2 的对比（verdict 准确率）

| 批次 | n | supported 占比 | llm_only | retrieval | retrieval_openweb | openweb−retrieval |
|---|---|---|---|---|---|---|
| v0（34 推文） | 141 | 33.3% | 18.4% | 28.4% | **40.4%** | +11.9pp（显著） |
| batch2 v2.1 | 121 | 64.5% | 24.8% | **45.5%** | 36.4% | −9.1pp（不显著） |
| batch2 v3.2 | 126 | 61.9% | 24.6% | **44.4%** | 37.3% | −7.1pp（不显著） |
| **batch3** | **131** | **49.6%** | 24.4% | **45.8%** | 38.9% | **−6.9pp（不显著）** |

**结论**：
1. **「检索 > 纯 LLM」三批全部成立**（batch3 +21.4pp / +14.5pp，均显著）。
2. **「开放网络检索最好」不复现**：v0 中 openweb 显著优于 retrieval；batch2（两版 gold）与 batch3 中都是 retrieval（冻结语料 BM25）更高，但 openweb−retrieval 的差在 batch2/batch3 都不显著（−7~−9pp，CI 跨 0）。三批合并看，没有证据支持「开放网络检索 > 冻结语料检索」。
3. batch3 的 supported 占比 49.6%，多数类基线低于所有检索臂的 4 类准确率（45.8/38.9 < 49.6%？——注意：49.6% > 45.8% 与 38.9%，**多数类基线仍略高于两检索臂**的 4 类准确率；balanced accuracy 下 retrieval 0.647 明显最高）。必须同时报 balanced accuracy。

## 一致性（36 条分层盲标）

- verdict 一致率 **31/36 = 86.1%，Cohen κ = 0.803**（≥0.8 刚过线）；条件命中 20/21。
- 按 gold 类：supported 0.929、qualified 0.800、unsupported 1.000、unverifiable 0.800。
- 5 条分歧：B3016（unverifiable↔qualified）、B3020（qualified↔unsupported）、B3069（unverifiable↔qualified）、B3114（supported↔qualified）、B3115（qualified↔unsupported）。详见 `AGREEMENT.md`、`agreement.json`。
- 第二标注者是另一模型实例（子代理 b3-blind），非人工。

## 限制

- gold 由 4 个并行子代理按 SCHEMA §6 写成，我是汇总者，未逐条复核所有 131 条；盲标 κ=0.803 刚过线。
- tweet 6（aleph-tx）检索结果不相关 → 6 条全部 unverifiable、evidence 为空（占 4.6%），会使所有臂在这 6 条上无信息；tweet 10 截图描述 2 条 unverifiable、4 条截断句 unverifiable。
- 条件召回是关键词口径（含通用词），v2/batch3 不可跨批比较。
- retrieval 语料是 gold-URL 池（oracle-ish，47 docs）→ gold URL 命中 66.9% vs openweb 22.9% 是口径优势。
- 时点数字按 2026-12-17 抓取；引擎：openweb 全为 parallel（batch3 无 429）。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch3/build_gold.py && python3 batch3/validate_batch3.py
python3 batch3/build_corpus_b3.py && python3 batch3/retrieve_b3.py
python3 retrieve_openweb.py --claims batch3/claims_batch3.jsonl --out-dir batch3/retrieval_openweb --engine parallel --shards 2
python3 run_baselines.py --arm llm_only  --claims batch3/claims_batch3.jsonl --out batch3/runs/llm_only.predictions.jsonl --model opencode-go/deepseek-v4.1-flash --workers 2
python3 run_baselines.py --arm retrieval --claims batch3/claims_batch3.jsonl --retrieval-dir batch3/retrieval --out batch3/runs/retrieval.predictions.jsonl --model opencode-go/deepseek-v4.1-flash --workers 2
python3 run_baselines.py --arm retrieval --claims batch3/claims_batch3.jsonl --retrieval-dir batch3/retrieval_openweb --out batch3/runs/retrieval_openweb.predictions.jsonl --model opencode-go/deepseek-v4.1-flash --workers 2
python3 score.py --claims batch3/claims_batch3.jsonl --results-dir batch3/results --runs-dir batch3/runs
python3 batch3/supplement.py --claims claims_batch3.jsonl --runs-dir runs --out results/supplement.json
```
