# Batch-3 v2.1 结果：全量盲标 26 条分歧复核改判后重评

- 生成时间：2026-12-18 09:16（Asia/Shanghai）
- 数据：`claims_batch3_v2_1.jsonl`（sha256 `cf84221cd497fea894cec447017097297d70d21d3e9ba0889e5e1d18a09b4ec4`，131 条 / 22 推文）
- gold 分布（v2.1）：supported 76 / qualified 25 / unsupported 5 / unverifiable 25（多数类基线 **58.0%**，balanced 0.250）；带条件 44 条 / 46 项条件；10 条无 evidence。
- 改判：26 条全量盲标分歧复核 → **采纳 17 条**（8 条 qualified→supported；4 条 qualified→unsupported；2 条 unverifiable→qualified；2 条 qualified→unverifiable；1 条 unverifiable→supported），**保留 gold 9 条**；逐条理由见 `../DECISIONS_v2_1.md`，脚本 `../reclassify_v2_1.py`。v2 gold（`claims_batch3_v2.jsonl`）保留冻结。
- 预测复用 `runs_v2/`（claim 文本与检索未变，仅重评分）。

## 一致性（v2.1 gold × 第二标注者）

- verdict 一致率 **122/131 = 93.1%，Cohen κ = 0.882**（v2 gold：80.2% / 0.674；old 36 样本 v1：86.1% / 0.803）
- 条件遗漏命中 39/46；余 9 条分歧：B3010、B3012、B3031、B3069、B3071、B3104、B3105、B3116、B3129（gold 保留，见 DECISIONS_v2_1.md）
- 注意：κ 的抬升来自按第二标注者判定改判（两标一致的选择性复核），不代表独立第三标注；一致性 ≠ 真值。

## 主表（v2.1，n=131）

| 指标 | llm_only | retrieval（BM25 52 docs） | retrieval_openweb |
|---|---|---|---|
| verdict 准确率（4 类） | 22.9% [15.3,31.3] | **39.7%** [30.5,48.1] | 32.1% [25.2,38.6] |
| balanced accuracy | 0.313 | **0.586** | 0.313 |
| 至少一条有效证据的 claim 比例 | 4.6% | 79.4% | 93.1% |
| 给出的 URL 命中 gold 证据的比例 | 1.7% | 69.4% | 22.3% |
| 证据链接有效率 | 100.0% | 98.4% | 95.7% |
| 条件遗漏召回（micro，关键词口径） | 80.4% | 84.8% | 89.1% |
| 多数类基线 | **58.0%**（0.250 balanced） | | |

配对差（按推文聚类 bootstrap 2000 次，95% CI）：
- retrieval − llm_only：**+16.8pp [+8.4, +25.4]**（显著）
- retrieval_openweb − llm_only：**+9.2pp [+0.0, +19.1]**（下界 0.0，临界）
- retrieval_openweb − retrieval：**−7.6pp [−17.6, +3.1]**（不显著）

误判类别（llm / retrieval / openweb）：overreject_supported 72 / 56 / 60；overreject_qualified 24 / 16 / 10；uncertainty_mismatch 3 / 4 / 9；false_supported 2 / 2 / 9；miss_condition 0 / 1 / 1。

## batch3 三个 gold 版本的对照

| gold | n | 多数类 | llm_only | retrieval | retrieval_openweb | ret−llm | ow−llm | ow−ret |
|---|---|---|---|---|---|---|---|---|
| v1（旧，t6 未补抓） | 131 | 49.6% | 24.4% | 45.8% | 38.9% | +21.4pp [+12.3,+30.3] | +14.5pp [+4.6,+25.2] | −6.9pp [−17.6,+3.8] |
| v2（t6 补抓后） | 131 | 51.1% | 22.1% | 42.7% | 37.4% | +20.6pp [+12.2,+29.5] | +15.3pp [+5.3,+25.8] | −5.3pp [−16.0,+5.3] |
| **v2.1（盲标复核改判后，现行）** | **131** | **58.0%** | **22.9%** | **39.7%** | **32.1%** | **+16.8pp [+8.4,+25.4]** | **+9.2pp [+0.0,+19.1]** | **−7.6pp [−17.6,+3.1]** |

**结论（v2.1 口径）**：三臂排序不变（retrieval > openweb > llm_only）；retrieval−llm_only 仍显著；ow−ret 仍不显著；ow−llm 降至临界（CI 下界 0.0）。多数类基线 58.0% 高于全部三臂的四类准确率；balanced accuracy 下 retrieval 0.586 最高（llm 0.313、openweb 0.313、多数类 0.250）。改判更多把 gold 推向 supported（76/131），使多数类基线偏高、两检索臂 4 类准确率较 v2 下降（−3.0 / −5.3pp）。

## 限制

- v2.1 的 κ=0.882 是「按第二标注者判定改判」后的一致性，属选择性复核；第二标注者是模型实例不是人。
- 采纳改判 17 条中 8 条转为 supported（conditions/amplification 清空，原条件保留在 `reclassified_from_conditions`）——gold 变得更「宽」，与 batch2 v2.1（8 条 qualified→unsupported，更严）方向相反，跨批不可直接比准确率绝对值。
- 仍保留 9 条 gold 与 B 的分歧（见 DECISIONS_v2_1.md）。
- 其余同 v2：条件召回关键词口径、retrieval 语料 gold-URL 池、单模型单次运行、时点数字按 2026-12-17/18。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch3/reclassify_v2_1.py
python3 batch3/validate_batch3.py batch3/claims_batch3_v2_1.jsonl
python3 batch2/agreement_v2.py batch3/claims_batch3_v2_1.jsonl batch3/agreement_full_v2_1.json batch3/blind_annotation_b_full.jsonl
python3 score.py --claims batch3/claims_batch3_v2_1.jsonl --results-dir batch3/results_v2_1 --runs-dir batch3/runs_v2
python3 batch3/supplement.py --claims claims_batch3_v2_1.jsonl --runs-dir runs_v2 --out results_v2_1/supplement.json
```
