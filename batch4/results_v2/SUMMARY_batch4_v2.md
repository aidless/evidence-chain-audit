# Batch-4 v2 结果：23 条盲标分歧复核改判后重评

- 生成时间：2026-12-18（Asia/Shanghai）
- 数据：`claims_batch4_v2.jsonl`（sha256 `d36ab9906b46bc78671f33f5d069abe3eaef148064c2c60c7dc380b9c2011722`，132 条 / 22 推文）
- gold 分布（v2）：supported 79 / qualified 21 / unsupported 4 / unverifiable 28（多数类基线 **59.8%**，balanced 0.250）；带条件 48 条 / 62 项；12 条无 evidence。
- 改判：23 条全量盲标分歧复核 → **采纳改判 7 条**（6 条 qualified→supported：B4022、B4028、B4049、B4051、B4052、B4110；1 条 supported→qualified：B4014），**保留 gold 16 条**；逐条理由见 `../DECISIONS_v2.md`，脚本 `../reclassify_v2.py`。v1 gold（`claims_batch4.jsonl`，`d1824e56…a33b`）冻结保留。
- 预测复用 `runs/`（claim 文本与检索未变，仅重评分）。

## 一致性（v2 gold × 第二标注者 B）

- verdict 一致率 **116/132 = 87.9%，Cohen κ = 0.782**（v1：82.6% / 0.697）
- 条件遗漏命中 37/62；余 16 条分歧（`agreement_full_v2.json`）
- 注意：κ 的抬升来自按第二标注者判定改判（选择性复核），不代表独立一致性。

## 主表（v2，n=132）

| 指标 | llm_only | retrieval（BM25 55 docs） | retrieval_openweb |
|---|---|---|---|
| verdict 准确率（4 类） | 23.5% [14.4,32.6] | **48.5%** [37.1,59.9] | 44.7% [35.6,53.8] |
| balanced accuracy | 0.316 | **0.529** | 0.459 |
| 至少一条有效证据的 claim 比例 | 2.3% | 79.5% | 97.0% |
| 给出的 URL 命中 gold 证据的比例 | 0.0% | 75.0% | 24.2% |
| 证据链接有效率 | 100.0% | 100.0% | 94.1% |
| 条件遗漏召回（micro，关键词口径） | 59.7% | 69.4% | 64.5% |
| 多数类基线 | **59.8%**（0.250 balanced） | | |

配对差（按推文聚类 bootstrap 2000 次，95% CI）：
- retrieval − llm_only：**+25.0pp [+14.4, +36.4]**（显著）
- retrieval_openweb − llm_only：**+21.2pp [+9.8, +32.6]**（显著）
- retrieval_openweb − retrieval：**−3.8pp [−15.2, +6.8]**（不显著）

## batch4 两个 gold 版本的对照

| gold | n | 多数类 | llm_only | retrieval | retrieval_openweb | ret−llm | ow−llm | ow−ret |
|---|---|---|---|---|---|---|---|---|
| v1（盲标前） | 132 | 56.1% | 23.5% | 47.0% | 44.7% | +23.5pp [+13.6,+33.3] | +21.2pp [+10.6,+31.8] | −2.3pp [−12.1,+7.6] |
| **v2（盲标分歧复核改判后，现行）** | **132** | **59.8%** | **23.5%** | **48.5%** | **44.7%** | **+25.0pp [+14.4,+36.4]** | **+21.2pp [+9.8,+32.6]** | **−3.8pp [−15.2,+6.8]** |

**结论（v2 口径）**：三臂排序不变（retrieval > openweb > llm_only）；retrieval−llm_only 与 ow−llm 均显著；ow−ret 仍不显著。多数类基线 59.8% 高于全部三臂的四类准确率；balanced accuracy 下 retrieval 0.529 最高（llm 0.316、openweb 0.459、多数类 0.250）。

## 限制

- v2 的 κ=0.782 是「按第二标注者判定改判」后的一致性，属选择性复核；第二标注者是模型实例不是人。
- 改判 7 条中 6 条转为 supported（conditions/amplification 清空，原条件保留在 `reclassified_from_conditions`），gold 变得更「宽」；B4014 一条 supported→qualified（条件由本次按 B 的 omitted_conditions 写入）。
- 仍保留 16 条与 B 的分歧（见 DECISIONS_v2.md）。
- gold 由 4 个子代理起草，本次只复核这 23 条分歧，其余 109 条未逐条独立复核。
- openweb 引擎混合（parallel 76 / exa 56）；条件召回关键词口径；retrieval 语料 gold-URL 池（oracle-ish）；单模型单次运行；时点数字按 2026-12-17/18。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch4/reclassify_v2.py
python3 batch4/validate_batch4.py batch4/claims_batch4_v2.jsonl
python3 batch4/agreement_v2_2.py claims_batch4_v2.jsonl agreement_full_v2.json blind_annotation_b_full.jsonl
python3 score.py --claims batch4/claims_batch4_v2.jsonl --results-dir batch4/results_v2 --runs-dir batch4/runs
python3 batch4/supplement.py --claims claims_batch4_v2.jsonl --runs-dir runs --out results_v2/supplement.json
```
