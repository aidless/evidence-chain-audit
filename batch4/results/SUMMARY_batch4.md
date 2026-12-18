# Batch-4 结果：第四批 22 推文（非工具类）/ 132 条 gold

- 生成时间：2026-12-18 09:57（Asia/Shanghai）
- 数据：`claims_batch4.jsonl`（sha256 `d1824e561e7a5ba49a312171c8120a2d754652779746bee0fcacbf483121a33b`，132 条 / 22 推文）
- gold：supported 74 / qualified 26 / unsupported 4 / unverifiable 28（多数类 **56.1%**，balanced 0.250）；带条件 53 条 / 67 项；12 条无 evidence。
- 模型：`opencode-go/deepseek-v4.1-flash`；三臂 132/132 有效（0 parse_fail）。检索：BM25 冻结语料 55 docs（`corpus_batch4.jsonl`）；openweb 132 条 0 error（**parallel 76 + exa 56**，parallel 429 后 exa 重试补齐）。

## 主表

| 指标 | llm_only | retrieval（BM25 55 docs） | retrieval_openweb |
|---|---|---|---|
| verdict 准确率（4 类） | 23.5% [14.4,32.6] | **47.0%** [35.6,58.3] | 44.7% [37.1,52.3] |
| balanced accuracy | 0.314 | **0.511** | 0.454 |
| 至少一条有效证据的 claim 比例 | 2.3% | 79.5% | 97.0% |
| 给出的 URL 命中 gold 证据的比例 | 0.0% | 75.0% | 24.2% |
| 证据链接有效率 | 100.0% | 100.0% | 94.1% |
| 条件遗漏召回（micro，关键词口径） | 58.2% | 67.2% | 65.7% |
| 条件遗漏召回（严格，仅 omitted_conditions） | 52.2% | 58.2% | 47.8% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |
| 多数类基线 | **56.1%**（0.250 balanced） | | |

配对差（按推文聚类 bootstrap 2000 次，95% CI）：
- retrieval − llm_only：**+23.5pp [+13.6, +33.3]**（显著）
- retrieval_openweb − llm_only：**+21.2pp [+10.6, +31.8]**（显著）
- retrieval_openweb − retrieval：**−2.3pp [−12.1, +7.6]**（不显著）

误判类别（llm/retrieval/openweb）：overreject 类与 false_supported 等见 `REPORT.md`。

## 全部 gold 版本的对照（verdict 准确率）

| 批次 | n | supported 占比 | llm_only | retrieval | retrieval_openweb | openweb−retrieval |
|---|---|---|---|---|---|---|
| v0（34 推文） | 141 | 34.8%（sup 49/141） | 19.1% | 28.4% | **41.8%** | +13.5pp（显著） |
| batch2 v2.1 | 121 | 64.5% | 24.8% | **45.5%** | 36.4% | −9.1pp（不显著） |
| batch2 v3.2 | 126 | 61.9% | 24.6% | **44.4%** | 37.3% | −7.1pp（不显著） |
| batch3 v2.1 | 131 | 58.0% | 22.9% | **39.7%** | 32.1% | −7.6pp（不显著） |
| **batch4** | **132** | **56.1%** | **23.5%** | **47.0%** | **44.7%** | **−2.3pp（不显著）** |

**结论**：四次批次中「检索 > 纯 LLM」都成立（batch4 ret−llm +23.5pp 显著、ow−llm +21.2pp 显著）；「openweb 最好」只在 v0 成立，batch2/3/4 都是冻结语料 BM25 最高，但 openweb−retrieval 差均不显著（batch4 仅 −2.3pp）。batch4 多数类基线 56.1% 仍高于三臂的四类准确率；balanced accuracy 下 retrieval 0.511 最高（llm 0.314、openweb 0.454、多数类 0.250）。盲标一致率 82.6%、κ=0.697（23 条分歧，qualified→supported 13 条为主）——批次 gold 可靠性同样低于 batch2。

## 限制

- openweb 引擎混合（parallel 76 / exa 56）；并行 429 重试后换引擎，与 batch3（全 parallel）不完全同质。
- 观点类多 → unverifiable 28/132；gold 由子代理起草、汇总，未逐条复盘；盲标第二标注者为模型实例非人，κ=0.697（<0.8），未改判。
- 薄证据 tweet 10/21/8（见 README）；若干为二手媒体，一手论文/官方公告页不在快照中。
- 条件召回关键词口径、跨批不可比；retrieval 语料 gold-URL 池（oracle-ish）；单模型单次运行；时点按 2026-12-17/18。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch4/build_gold.py && python3 batch4/validate_batch4.py batch4/claims_batch4.jsonl
python3 batch4/build_corpus_b4.py && python3 batch4/retrieve_b4.py
python3 retrieve_openweb.py --claims batch4/claims_batch4.jsonl --out-dir batch4/retrieval_openweb --engine parallel --shards 2
python3 retrieve_openweb.py --claims batch4/claims_batch4.jsonl --out-dir batch4/retrieval_openweb --engine exa --shards 1 --retry-errors
python3 run_baselines.py --arm llm_only --model opencode-go/deepseek-v4.1-flash --claims batch4/claims_batch4.jsonl --out batch4/runs/llm_only.predictions.jsonl --workers 4
python3 run_baselines.py --arm retrieval --model opencode-go/deepseek-v4.1-flash --claims batch4/claims_batch4.jsonl --retrieval-dir batch4/retrieval --out batch4/runs/retrieval.predictions.jsonl --workers 4
python3 run_baselines.py --arm retrieval --model opencode-go/deepseek-v4.1-flash --claims batch4/claims_batch4.jsonl --retrieval-dir batch4/retrieval_openweb --out batch4/runs/retrieval_openweb.predictions.jsonl --workers 4
python3 score.py --claims batch4/claims_batch4.jsonl --results-dir batch4/results --runs-dir batch4/runs
python3 batch4/supplement.py --claims claims_batch4.jsonl --runs-dir runs --out results/supplement.json
```
