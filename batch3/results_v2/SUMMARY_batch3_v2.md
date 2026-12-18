# Batch-3 v2 结果：补抓 tweet 6（aleph-tx）证据并复核 gold 后重算

- 生成时间：2026-12-18 09:10（Asia/Shanghai）
- 数据：`claims_batch3_v2.jsonl`（sha256 `e83e619b15ace1267329b46b0beefa9b1e48c5f57b70d6a4a3d38287ea99a7be`，131 条 / 22 推文；v1 `claims_batch3.jsonl` sha `ae3a351a…f01c` 冻结保留）
- gold 分布（v2）：supported 67 / qualified 36 / unverifiable 26 / unsupported 2（多数类基线 **51.1%**，balanced 0.250）；带条件 53 条 / 57 项条件；10 条无 evidence。
- 模型：`opencode-go/deepseek-v4.1-flash`（同 v1）；三臂 131/131 有效、0 parse_fail。

## 与 v1 的差异（本次改了什么）

1. **tweet 6（aleph-tx，2133107948809527737）证据补抓**：v1 时搜索引擎只命中无关页面（weslylaboy/sota、linux.do、v2ex），6 条全判 unverifiable。2026-12-18 找到仓库 `github.com/AlephTX/aleph-tx`，在 `evidence_deep/2133107948809527737.json` 追加 6 页（仓库页、commits 页、README、LICENSE、AGENTS.md、GitHub API 790 条 commit 列表）。`gold/part_v2_t6.py` 复核 6 条：**B3031 unverifiable→qualified**（仓库有 CLAUDE.md/.claude hooks、Aleph (AI Agent) 155 次提交、137 条提交信息含 Claude，但未说明模型型号/范围）、**B3034 unverifiable→supported**（公开仓库、永续合约执行/研究基础设施）、**B3035 unverifiable→supported**（公开 + MIT）；B3030/B3032/B3033 维持 unverifiable（六个月业余时间/几万美元 token/与业内大佬交流仍是自述）。v1→v2 仅这 3 条 verdict 变化（65/35/29/2 → 67/36/26/2）。
2. **retrieval（BM25 冻结语料）**：`corpus_batch3_v2.jsonl` 52 docs（+5 个新证据 URL）。BM25 统计量变化使 24/131 条 claim 的 top-3 命中集变化（不只 t6）；因此 **retrieval 臂 131 条整批重跑**（`runs_v2/retrieval.predictions.jsonl`；与 v1 预测相比 29/131 条 verdict 不同）。
3. **retrieval_openweb**：t6 的 6 条用同一 query（claim 文本）重查（引擎 parallel），结果仍基本不相关（B3035 命中推文自身的 X 页标题）；只重跑这 6 条的臂预测（1 条 verdict 变化：B3035 unverifiable→supported），其余 125 条沿用 v1 预测。
4. **llm_only**：claim 文本未变，沿用 v1 预测（131 条完全相同）。
5. **一致性**：全量盲标（131 条，v2 gold）一致率 80.2%、κ=0.674（未过 0.8），26 条分歧——详见 `../AGREEMENT_FULL.md`。

## 主表（v2，n=131）

| 指标 | llm_only | retrieval（BM25 52 docs） | retrieval_openweb |
|---|---|---|---|
| verdict 准确率（4 类） | 22.1% [14.5,30.2] | **42.7%** [34.4,50.8] | 37.4% [30.3,43.9] |
| balanced accuracy | 0.253 | **0.502** | 0.440 |
| 至少一条有效证据的 claim 比例 | 4.6% | 79.4% | 93.1% |
| 给出的 URL 命中 gold 证据的比例 | 1.7% | 69.4% | 22.3% |
| 证据链接有效率 | 100.0% | 98.4% | 95.7% |
| 条件遗漏召回（micro，关键词口径） | 77.2% | 80.7% | 87.7% |
| 解析成功率 | 100.0% | 100.0% | 100.0% |
| 多数类基线 | **51.1%**（0.250 balanced） | | |

配对差（按推文聚类 bootstrap 2000 次，95% CI）：
- retrieval − llm_only：**+20.6pp [+12.2, +29.5]**（显著）
- retrieval_openweb − llm_only：**+15.3pp [+5.3, +25.8]**（显著）
- retrieval_openweb − retrieval：**−5.3pp [−16.0, +5.3]**（不显著）

误判类别（llm / retrieval / openweb）：overreject_supported 63 / 48 / 52；overreject_qualified 35 / 19 / 13；false_supported 3 / 1 / 9；uncertainty_mismatch 1 / 5 / 7；miss_condition 0 / 2 / 1。

## 与 v1、前两批的对比（verdict 准确率）

| 批次 | n | supported 占比 | llm_only | retrieval | retrieval_openweb | openweb−retrieval |
|---|---|---|---|---|---|---|
| v0（34 推文，gold v1） | 141 | 33.3% | 18.4% | 28.4% | **40.4%** | +11.9pp（显著） |
| batch2 v2.1 | 121 | 64.5% | 24.8% | **45.5%** | 36.4% | −9.1pp（不显著） |
| batch2 v3.2 | 126 | 61.9% | 24.6% | **44.4%** | 37.3% | −7.1pp（不显著） |
| batch3 v1（旧） | 131 | 49.6% | 24.4% | **45.8%** | 38.9% | −6.9pp（不显著） |
| **batch3 v2（现行）** | **131** | **51.1%** | **22.1%** | **42.7%** | **37.4%** | **−5.3pp（不显著）** |

**结论（v2 口径）**：
1. 「检索 > 纯 LLM」三批全部成立（ret−llm +20.6pp，显著；ow−llm +15.3pp，显著）。
2. 「开放网络检索最好」只在 v0 成立；batch2 两版 gold 与 batch3（v1/v2）都是冻结语料 BM25 更高，差在 −5~−9pp 且 CI 跨 0。
3. 多数类基线 51.1% 仍高于两检索臂的 4 类准确率（42.7% / 37.4%）；balanced accuracy 下 retrieval 0.502 最高（llm 0.253、openweb 0.440、多数类 0.250）。
4. 与 v1 相比，v2 三臂准确率略降（−2.3 / −3.1 / −1.5pp）：t6 的 6 条由全 unverifiable 改为 1 qualified + 2 supported + 3 unverifiable，v1 的 6/6 unverifiable 里有 3 条属「判对」的偶然；同时 BM25 语料变化改动了 24 条检索命中。

## 限制

- **全量盲标 κ=0.674 < 0.8**（26 条分歧；qualified 36 条里 B 只同意 18 条）——batch3 的 gold 可靠性低于 batch2（κ=0.884/0.888），「qualified ↔ supported」的边界最不稳；本次未按盲标改判 gold。旧 36 条样本（v1 gold）的 κ=0.803 不能作为现行一致性口径。
- tweet 6 的归属关联来自推文自述（t.co→需登录的 X 文章，未抓正文；仓库组织 AlephTX 的博客与 owner vimday 的博客同为 alphawink.com），B3034/B3035 判 supported 带这一限定（见 `gold/part_v2_t6.py` gold_note）。
- 其余同 v1：gold 由子代理起草、汇总，未逐条人工复核；条件召回关键词口径、跨批不可比；retrieval 语料是 gold-URL 池（oracle-ish）；第二标注者是模型实例不是人；时点数字按 2026-12-17/18 抓取。
- 重跑范围：只有 retrieval 臂整批重跑；openweb 与 llm_only 复用未改动部分的 v1 预测（理由见上）。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch3/build_gold_v2.py && python3 batch3/validate_batch3.py batch3/claims_batch3_v2.jsonl
python3 batch3/build_corpus_b3_v2.py && python3 batch3/retrieve_b3_v2.py
python3 run_baselines.py --arm retrieval --model opencode-go/deepseek-v4.1-flash \
  --claims batch3/claims_batch3_v2.jsonl --retrieval-dir batch3/retrieval_v2 \
  --out batch3/runs_v2/retrieval.predictions.jsonl --workers 4
python3 retrieve_openweb.py --claims batch3/claims_batch3_v2_t6.jsonl \
  --out-dir batch3/retrieval_openweb_v2_t6 --engine parallel --shards 2
python3 run_baselines.py --arm retrieval --model opencode-go/deepseek-v4.1-flash \
  --claims batch3/claims_batch3_v2_t6.jsonl --retrieval-dir batch3/retrieval_openweb_v2 \
  --out batch3/runs_v2/retrieval_openweb_t6.predictions.jsonl --workers 2
python3 score.py --claims batch3/claims_batch3_v2.jsonl --results-dir batch3/results_v2 --runs-dir batch3/runs_v2
python3 batch3/supplement.py --claims claims_batch3_v2.jsonl --runs-dir runs_v2 --out results_v2/supplement.json
python3 batch2/agreement_v2.py ../batch3/claims_batch3_v2.jsonl ../batch3/agreement_full.json ../batch3/blind_annotation_b_full.jsonl
```
