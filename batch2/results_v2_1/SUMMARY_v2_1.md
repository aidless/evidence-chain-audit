# Batch-2 v2.1（按第二标注者裁定的 8 条改判）+ v3.1

- 日期：2026-12-17 21:47（Asia/Shanghai）
- `claims_batch2_v2_1.jsonl`（121 条，sha256 `8e7ea39ee931e6506b3312c157965cf6b385a0100702f3438acb1ad8cae22651`，`SHA256SUMS_batch2_v2_1`）
- 改判：把 v2 新增的 8 条（G108 G109 G110 G113 G115 G116 G118 G119）由 qualified → **unsupported**；仅改 verdict 与记账字段（`reclassified_from`/`reclassified_in`/gold_note 追加说明），claim 文本/条件/证据未动。脚本 `reclassify_v21.py`。
- 同步：v3 的同 8 条也改判 → `claims_batch2_v3_1.jsonl`（126 条，sha256 `540b56af…f77e`，`SHA256SUMS_batch2_v3_1`）。
- 分布：v2.1 = sup 78 / qual 14 / unsup 12 / unver 17（supported 64.5%）；v3.1 = sup 78 / qual 17 / unsup 14 / unver 17（supported 61.9%）。
- 预测复用：claim 文本未变，三臂预测 `runs_v2/`、`runs_v3/` 原样复用，只重评分（`results_v2_1/`、`results_v3_1/`，url_cache 复用）。

## 一致性（36 条盲标样本）

| 指标 | v2 | **v2.1** |
|---|---|---|
| verdict 一致率 | 25/36 = 69.4% | **33/36 = 91.7%** |
| Cohen κ | 0.586 | **0.884**（≥0.8 达成） |
| gold=qualified 一致 | 7/17 | 7/9 = 77.8% |
| gold=unsupported 一致 | 3/4 | 11/12 = 91.7% |
| supported / unverifiable | 11/11、4/4 | 11/11、4/4 |
| 条件命中（B 的 omitted_conditions） | 19/21 | 19/21 |

剩余 3 条分歧（保留 my gold 判法，不做改动）：G047、G073（我 qualified vs B supported，属 definition_stretch 判法差异）、G120（我 unsupported vs B qualified，属数字归属错误是否算 hard fail 的差异）。

## 结果（三臂，按推文聚类 bootstrap 2000 次，95% CI）

v2.1（n=121）verdict 准确率：

| 臂 | acc | 95% CI | balanced acc |
|---|---|---|---|
| llm_only | 24.8% | [17.1, 32.8] | 0.380 |
| retrieval | **45.5%** | [36.2, 55.3] | **0.564** |
| retrieval_openweb | 36.4% | [29.9, 43.0] | 0.342 |
| 多数类基线 | 64.5% | — | 0.250 |

配对差：retrieval−llm **+20.7pp [+13.1, +28.4]**；openweb−llm **+11.6pp [+2.7, +21.0]**；openweb−retrieval **−9.1pp [−20.0, +2.5]**（不显著）。
条件召回（micro，含关键词口径伪影，不可跨版本比较）：llm 61.5% / ret 73.1% / ow 65.4%；gold=qualified 子集：50.0% / 57.1% / 57.1%。
证据链：有效证据 claim 比例 5.8% / 82.6% / 95.9%；gold URL 命中 2.6% / 64.7% / 29.3%（与 v2 同，未重算预测）。

v3.1（n=126）：llm 23.8% [16.3,31.6] / ret **45.2%** [35.7,55.3] / ow 35.7% [29.0,42.6]；balanced 0.362 / 0.551 / 0.329；ret−llm +21.4pp [+14.3,+28.7]、ow−llm +11.9pp [+3.8,+20.8]、ow−ret −9.5pp [−20.5,+1.7]。

## 结论

- 改判后与第二标注者 κ 0.884（≥0.8），v2.1 成为当前主 gold（v1 的 106 条未动；v2.1 只动了 v2 新增 8 条的 verdict 标签）。
- 排序不变且差距拉大：retrieval > openweb > llm_only；retrieval 对 llm 的增益 +20.7pp，openweb 对 retrieval 仍不显著。
- retrieval 臂在那 8 条上原本就多判 unsupported：把 claim 按「强读法」判时，它的 unsupported 召回升到 0.833（10/12），这是 acc 从 39.7% 升到 45.5% 的来源——说明该臂的优势部分来自它对强读法的否定判断，而非事实检索更强；写论文时要写明。
