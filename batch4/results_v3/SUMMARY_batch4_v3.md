# Batch-4 v3 结果：保留 16 条分歧按三标多数票改判后重评

- 生成时间：2026-12-18（Asia/Shanghai）
- 数据：`claims_batch4_v3.jsonl`（sha256 `295f589e98a9aeb90dfd32a36b2fc26e587f45422933f0861da90b81267505f5`，132 条 / 22 推文）
- gold 分布（v3）：supported 81 / qualified 18 / unsupported 5 / unverifiable 28（多数类基线 **61.4%**，balanced 0.250）；带条件 45 条 / 57 项；12 条无 evidence。
- 改判：对 v2 保留的 16 条分歧，按 {v2 gold, B, Qwen4-35B-A3B} 三票多数（2/3 才翻；三票各一保留 gold）重议 → **翻判 7 条、保留 9 条**。
  - 翻判：B4002 qualified→supported、B4085 qualified→supported、B4116 qualified→supported、B4007 supported→unverifiable、B4035 unverifiable→qualified、B4072 unverifiable→unsupported、B4074 qualified→unverifiable。
  - 保留：B4016、B4039、B4040、B4041、B4089、B4099（Qwen 与 gold 同判）与 B4045、B4095、B4104（三票各一）。
  - 逐条票数与理由见 `../DECISIONS_v3.md`，脚本 `../reclassify_v3.py`。v2 冻结保留。
- 预测复用 `runs/`（claim 文本与检索未变，仅重评分）。

## 一致性（v3 gold × 第二标注者 B）

- verdict 一致率 **123/132 = 93.2%，Cohen κ = 0.876**（v2：87.9% / 0.782；v1：82.6% / 0.697）
- 条件遗漏命中 37/57；余 9 条分歧（`agreement_full_v3.json`）
- 注意：κ 的抬升来自按标注者多数票改判（选择性复核），不代表独立一致性；第三标注者也是模型。

## 主表（v3，n=132）

| 指标 | llm_only | retrieval（BM25 55 docs） | retrieval_openweb |
|---|---|---|---|
| verdict 准确率（4 类） | 23.5% [12.9,34.8] | **47.0%** [36.4,56.8] | 45.5% [35.6,56.1] |
| balanced accuracy | 0.305 | 0.484 | **0.492** |
| 至少一条有效证据的 claim 比例 | 2.3% | 79.5% | 97.0% |
| 给出的 URL 命中 gold 证据的比例 | 0.0% | 75.0% | 24.2% |
| 证据链接有效率 | 100.0% | 100.0% | 94.1% |
| 条件遗漏召回（micro，关键词口径） | 63.2% | 71.9% | 68.4% |
| 多数类基线 | **61.4%**（0.250 balanced） | | |

配对差（按推文聚类 bootstrap 2000 次，95% CI）：
- retrieval − llm_only：**+23.5pp [+12.9, +34.8]**（显著）
- retrieval_openweb − llm_only：**+22.0pp [+7.6, +36.4]**（显著）
- retrieval_openweb − retrieval：**−1.5pp [−13.6, +9.8]**（不显著）

## batch4 三个 gold 版本的对照

| gold | n | 多数类 | llm_only | retrieval | retrieval_openweb | ret−llm | ow−llm | ow−ret |
|---|---|---|---|---|---|---|---|---|
| v1（盲标前） | 132 | 56.1% | 23.5% | 47.0% | 44.7% | +23.5pp [+13.6,+33.3] | +21.2pp [+10.6,+31.8] | −2.3pp [−12.1,+7.6] |
| v2（盲标分歧复核） | 132 | 59.8% | 23.5% | 48.5% | 44.7% | +25.0pp [+14.4,+36.4] | +21.2pp [+9.8,+32.6] | −3.8pp [−15.2,+6.8] |
| **v3（第三标注多数票，现行）** | **132** | **61.4%** | **23.5%** | **47.0%** | **45.5%** | **+23.5pp [+12.9,+34.8]** | **+22.0pp [+7.6,+36.4]** | **−1.5pp [−13.6,+9.8]** |

**结论（v3 口径）**：三臂排序在四类准确率为 retrieval > openweb > llm_only；ret−llm 与 ow−llm 显著；ow−ret 不显著（−1.5pp）。多数类基线 61.4% 高于全部三臂的四类准确率；balanced accuracy 下 openweb 0.492 略高于 retrieval 0.484（llm 0.305，多数类 0.250）——注意这与 v1/v2 的 retrieval 最高不同。

## 限制

- v3 的 κ=0.876 是「按标注者多数票改判」后的一致性，属选择性复核；第二/第三标注者是模型实例不是人。
- 翻判 7 条中 3 条 qualified→supported（B4002、B4085、B4116）清空 conditions/amplification（旧条件存 `reclassified_from_conditions`），gold 变「宽」；B4007 supported→unverifiable 加 `unsourced`。
- 仍保留 9 条与 B 的分歧（B4016、B4039、B4040、B4041、B4045、B4089、B4095、B4099、B4104）。
- gold 由 4 个子代理起草；本次只复核 16 条分歧，其余未逐条人工复核。
- openweb 引擎混合（parallel 76 / exa 56）；条件召回关键词口径；retrieval 语料 gold-URL 池（oracle-ish）；单模型单次运行；时点数字按 2026-12-17/18。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch4/reclassify_v3.py
python3 batch4/validate_batch4.py batch4/claims_batch4_v3.jsonl
python3 batch4/agreement_v2_2.py claims_batch4_v3.jsonl agreement_full_v3.json blind_annotation_b_full.jsonl
python3 score.py --claims batch4/claims_batch4_v3.jsonl --results-dir batch4/results_v3 --runs-dir batch4/runs
python3 batch4/supplement.py --claims claims_batch4_v3.jsonl --runs-dir runs --out results_v3/supplement.json
```
