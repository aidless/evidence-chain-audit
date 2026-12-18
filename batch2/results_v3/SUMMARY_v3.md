# Batch-2 v3（再补非 supported 子主张）+ 盲标一致性一览

- 日期：2026-12-17 21:41（Asia/Shanghai）
- 数据：`claims_batch2_v3.jsonl`（sha256 `d7f678fe2d3f614672f6f300db16f21f9372a321d2d9d93ab69bca698a4ffb7b`，见 `SHA256SUMS_batch2_v3`）
- v3 变更：v2 的 121 条逐字不动 + `gold/part_v3.py` 5 条（G122–G126：**2 unsupported + 3 qualified**，全部用已有 `evidence_deep`）。
- 三臂 126/126 有效（0 parse_fail）；预测 `runs_v3/`；语料同 v2（39 docs，未新增 URL）；BM25 检索 `retrieval_v3/`（v2 的 121 条复用 + 5 条新算）；openweb `retrieval_openweb_v3/`（v2 121 条复用 + 5 条新抓，引擎 parallel 116 / keenable 7 / tavily 3，0 error）。

## v3 新增 5 条

| id | 推文 | verdict | 主张 |
|---|---|---|---|
| G122 | 14 | unsupported | 推文所引论文的作者是一群中国研究者 |
| G123 | 19 | unsupported | 「工具调用」和「任务完成」两项都各自 +11 分（工具调用实测只 +4~5 分） |
| G124 | 8 | qualified | 95.61% 代表通用机器人能力（含真机）——实为 4 任务、Direct macro SR、无真机实验 |
| G125 | 2 | qualified | 可从任意 CT/MRI 影像稳定分隔——README 原文是 most images，且非医疗器械 |
| G126 | 4 | qualified | 50× 适用于所有平台/输入/用法——官方口径为单线程编码 up-to 50× |

## 分布与结果

| 版本 | n | supported | qualified | unsupported | unverifiable | 多数类基线 |
|---|---|---|---|---|---|---|
| v1 | 106 | 78 | 9 | 2 | 17 | 73.6% |
| v2 | 121 | 78 | 22 | 4 | 17 | 64.5% |
| **v3** | **126** | **78** | **25** | **6** | **17** | **61.9%** |

verdict 准确率（4 类，按推文聚类 bootstrap 95% CI）：

| 臂 | v1 | v2 | v3 |
|---|---|---|---|
| llm_only | 24.5% [16.4,32.7] | 22.3% [14.9,29.7] | 21.4% [14.3,28.7] |
| retrieval | 40.6% [32.4,50.0] | 39.7% [32.1,47.9] | **39.7% [31.8,48.3]** |
| retrieval_openweb | 36.8% [27.7,45.6] | 36.4% [28.4,44.2] | 35.7% [27.6,43.9] |

v3 配对差：retrieval−llm **+18.3pp [+10.2,+25.8]**；openweb−llm **+14.3pp [+5.4,+23.0]**；openweb−retrieval **−4.0pp [−14.2,+6.3]**（不显著）。
balanced accuracy（`results_v3/supplement.json`）：llm 0.291、retrieval **0.493**、openweb 0.301、多数类 0.250。
证据链：有效证据 claim 比例 5.6% / 80.2% / 96.0%；gold URL 命中 2.5% / 63.6% / 28.9%。
→ 三次改 gold（106→121→126）排序都不变：retrieval > openweb > llm_only；两检索臂 vs llm 均显著，openweb vs retrieval 均不显著。

## ⚠️ v2/v3 的标注被第二标注者部分否定（见 results_v2/AGREEMENT.md）

盲标 36 条（15 条 v2 新增 + 21 条 v1 抽样）：**总体一致率 69.4%、κ=0.586（未达 0.8）**；
分层：v1 抽样 **90.5%**（19/21）✅，v2 新增 **40%**（6/15）❌。分歧集中在：v2 的 8 条「强读法」qualified 被 B 判 unsupported；
+b2 的 G047/G073 被判 supported；G120 被判 qualified。条件层面 19/21 一致。
结论：v1 的 gold 站得住；v2 新增的 13 条「隐含强读法」边界有争议，v3 沿用 v2 的判法，**审稿前需按 AGREEMENT.md 的 (a)/(b)/(c) 选一个处置**。v3 的 G124/G125/G126 同样是细化读法，未进盲标样本。

## 关于「再补 6–8 条 unsupported」

按「用已有 evidence、不新增来源」的约束，我把 22 条推文逐条扫过 evidence_deep：**可独立成立的 unsupported 只有 G122（t14 作者归属）与 G123（t19 数字拆分）两条**；
其余候选项要么与已有 claim 重复（如 G065/G066/G120），要么证据只支持「查无实据」（v1 口径=unverifiable，如榜单名次）或「条件缺失」（qualified，如 G124–G126）。
为不让四类失真，我没有把 qualified 硬写成 unsupported，只用 3 条 qualified 补足到 5 条。若坚持把 unsupported 补到 10 条，需要放宽「不重复计数」或「不新增来源」之一。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch2/build_gold_v3.py && python3 batch2/validate_batch2.py batch2/claims_batch2_v3.jsonl
# retrieval_v3 / retrieval_openweb_v3 / runs_v3 已在盘上；score.py 见 README
python3 score.py --claims batch2/claims_batch2_v3.jsonl --results-dir batch2/results_v3 --runs-dir batch2/runs_v3
python3 batch2/supplement.py --claims claims_batch2_v3.jsonl --runs-dir runs_v3 --out results_v3/supplement.json
```
