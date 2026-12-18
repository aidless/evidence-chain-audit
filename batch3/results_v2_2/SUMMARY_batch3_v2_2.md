# Batch-3 v2.2 结果：9 条保留分歧按第三标注多数票重议后重评

- 生成时间：2026-12-18（Asia/Shanghai）
- 数据：`claims_batch3_v2_2.jsonl`（sha256 `bda579537dadf2d13365d084fd61b0dcbe3ce5797fe87b9f1eb454e863bfd8fb`，131 条 / 22 推文）
- gold 分布（v2.2）：supported 75 / qualified 26 / unsupported 6 / unverifiable 24（多数类基线 **57.3%**，balanced 0.250）；带条件 45 条 / 50 项条件；10 条无 evidence。
- 改判：对 v2.1 保留的 9 条分歧，按 {v2.1 gold, B, Qwen4-35B-A3B, Kimi-K3.1-Pro} 多数票重议 → **翻判 6 条、保留 3 条**：
  - 翻判：B3031 qualified→supported、B3129 qualified→supported、B3071 supported→qualified、B3105 supported→qualified、B3116 supported→qualified、B3069 unverifiable→unsupported。
  - 保留：B3010（2:2 平票）、B3012（qualified 3 票）、B3104（qualified 2:1）。
  - 逐条票数与理由见 `../DECISIONS_v2_2.md`，脚本 `../reclassify_v2_2.py`。v2.1 与 v2 冻结保留。
- 预测复用 `runs_v2/`（claim 文本与检索未变，仅重评分）。

## 一致性（v2.2 gold × 第二标注者 B）

- verdict 一致率 **127/131 = 96.9%，Cohen κ = 0.948**（v2.1：93.1% / 0.882；v2：80.2% / 0.674）
- 余 4 条分歧：B3010、B3012、B3069、B3104
- **注意**：κ 连续抬升（0.674 → 0.882 → 0.948）来自按第二/第三标注者改判后的选择性复核，**不是独立一致性**；第三标注者本身也是模型。

## 主表（v2.2，n=131）

| 指标 | llm_only | retrieval（BM25 52 docs） | retrieval_openweb |
|---|---|---|---|
| verdict 准确率（4 类） | 22.9% [15.2,31.5] | **42.0%** [33.6,50.4] | 32.1% [25.2,38.5] |
| balanced accuracy | 0.314 | **0.611** | 0.313 |
| 至少一条有效证据的 claim 比例 | 4.6% | 79.4% | 93.9% |
| 给出的 URL 命中 gold 证据的比例 | 1.7% | 69.4% | 22.3% |
| 证据链接有效率 | 100.0% | 97.3% | 97.4% |
| 条件遗漏召回（micro，关键词口径） | 76.0% | 86.0% | 86.0% |
| 条件遗漏召回（严格） | 70.0% | 84.0% | 78.0% |
| 多数类基线 | **57.3%**（0.250 balanced） | | |

配对差（按推文聚类 bootstrap 2000 次，95% CI）：
- retrieval − llm_only：**+19.1pp [+11.4, +27.3]**（显著）
- retrieval_openweb − llm_only：**+9.2pp [+0.0, +18.5]**（下界 0.0，临界）
- retrieval_openweb − retrieval：**−9.9pp [−19.9, 0.0]**（上界 0.0，临界）

误判类别（llm / retrieval / openweb）：overreject_supported 71 / 55 / 59；overreject_qualified 24 / 15 / 11；uncertainty_mismatch 4 / 3 / 9；false_supported 2 / 2 / 9；miss_condition 0 / 1 / 1。

## batch3 四个 gold 版本的对照

| gold | n | 多数类 | llm_only | retrieval | retrieval_openweb | ret−llm | ow−llm | ow−ret |
|---|---|---|---|---|---|---|---|---|
| v1（t6 未补抓） | 131 | 49.6% | 24.4% | 45.8% | 38.9% | +21.4pp [+12.3,+30.3] | +14.5pp [+4.6,+25.2] | −6.9pp [−17.6,+3.8] |
| v2（t6 补抓后） | 131 | 51.1% | 22.1% | 42.7% | 37.4% | +20.6pp [+12.2,+29.5] | +15.3pp [+5.3,+25.8] | −5.3pp [−16.0,+5.3] |
| v2.1（盲标分歧复核改判后） | 131 | 58.0% | 22.9% | 39.7% | 32.1% | +16.8pp [+8.4,+25.4] | +9.2pp [+0.0,+19.1] | −7.6pp [−17.6,+3.1] |
| **v2.2（第三标注多数票重议后，现行）** | **131** | **57.3%** | **22.9%** | **42.0%** | **32.1%** | **+19.1pp [+11.4,+27.3]** | **+9.2pp [+0.0,+18.5]** | **−9.9pp [−19.9,+0.0]** |

**结论（v2.2 口径）**：三臂排序不变（retrieval > openweb > llm_only）；retrieval−llm_only 显著；ow−llm 与 ow−ret 均为临界（CI 端点在 0.0）；多数类基线 57.3% 高于全部三臂的四类准确率；balanced accuracy 下 retrieval 0.611 最高（llm 0.314、openweb 0.313、多数类 0.250）。

## 限制

- v2.2 的 κ=0.948 是「按第二/第三标注者多数票改判」后的一致性，属选择性复核；第二/第三标注者都是模型实例不是人。
- 翻判 6 条中 3 条 supported→qualified 的 conditions/amplification 是本次按 B/Qwen/Kimi 的 omitted_conditions 共识新写入的；2 条 qualified→supported 清空了原条件（旧条件在 `reclassified_from_conditions`）——gold 在两条变「宽」、三条变「严」，跨批不可直接比准确率绝对值。
- 仍保留 4 条与 B 的分歧（B3010、B3012、B3069、B3104）。
- 其余同 v2：条件召回关键词口径、retrieval 语料 gold-URL 池（oracle-ish）、单模型单次运行、时点数字按 2026-12-17/18。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch3/reclassify_v2_2.py
python3 batch3/validate_batch3.py batch3/claims_batch3_v2_2.jsonl
python3 batch3/agreement_v2_2.py claims_batch3_v2_2.jsonl agreement_full_v2_2.json blind_annotation_b_full.jsonl
python3 score.py --claims batch3/claims_batch3_v2_2.jsonl --results-dir batch3/results_v2_2 --runs-dir batch3/runs_v2
python3 batch3/supplement.py --claims claims_batch3_v2_2.jsonl --runs-dir runs_v2 --out results_v2_2/supplement.json
```
