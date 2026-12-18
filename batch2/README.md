# Batch-2 复现集：第二批推文（22 条）· 106 条 gold 子主张

## 目的

第一批 34 推文 / 141 条 gold（`../claims.jsonl`、`../claims_v1.jsonl`）上，开放网络检索臂 verdict 准确率最高。
本批在**同一套 SCHEMA v1 判据**下换一批推文重做，检验该结论是否只对原语料成立。

## 构造流程

1. **推文来源**：`notes/xhome-20261217/tweets.json` + `tweets-2.json`（370 条去重），按第一批同题材（AI 工具 / GitHub 项目 / 开源论文）
   人工筛选 22 条：先 17 条（12-17 15:03 选入），后补 5 条（17:36 追加以凑 ≥100 条子主张）。
   顺序与 `tweets.jsonl` 行序一致（`tweet_no` 1–22）。
2. **证据采集**（`collect_evidence.py`）：每条推文用原文（前 220 字）走 `dsh-free-search` stdio MCP（engine=parallel）→ 6 条结果 →
   抓前 3 个页面 → `evidence/<tweet_id>.json`。随后 `deepen_evidence.py` 用 35k 字符窗口重抓正文 → `evidence_deep/<tweet_id>.json`。
   `add_sources.py` 补入少量必要页面（官方 GitHub 仓库页、arXiv API、事实核查页等）。
   全部 22 条 `evidence_deep` 有页面正文（少数页面抓取失败，status=0）。
3. **gold 标注**：按 `../SCHEMA.md`（含 §6 v1 修订）读 `evidence_deep` 后写 `gold/part{1,2,3}.py`，
   `build_gold.py` 生成 `claims_batch2.jsonl`（id `G001`–`G106`，字段同 v0，`src` 指向对应 evidence_deep 文件），
   `validate_batch2.py` 校验（11 项 PASS），哈希 `SHA256SUMS_batch2` 冻结。

## 数据概览

- 106 条子主张 / 22 条推文（每条 3–6 条，均值 4.8）。
- verdict：supported 78、qualified 9、unsupported 2、unverifiable 17。
- 带 conditions 的 claim 11 条（每条 1 个 condition）；amplification：unsourced 17、condition_omission 5、
  definition_stretch 2、absolute_overclaim 2、protocol_mismatch 1、attribution_mismatch 1、evidence_substitution 1。
- 101 条带 evidence URL（去重 36 个 URL）。
- claim_type：capability 33、entity 24、numeric 20、general 19、attribution 5、causal 2、comparison/definition/quote 各 1。

## ⚠️ 必读限制（batch2 特有）

- **证据先行标注偏差**：批 2 的核对是「先看证据再写主张」（v0 是「从已核实的深研报告抽主张」），
  因此抽出的子主张偏向可核实的内容 → supported 占 78/106（73.6%）。
  多数类「永远判 supported」基线 = 73.6%，所以 **verdict accuracy 必须与 73.6% 基线对比**，
  并同时报 balanced accuracy（见 `results/REPORT.md` 与 `supplement.py` 输出）；不能与 v0 的 18–40% 直接比数值。
  condition 类指标只在 9 条 qualified 上计算（n 很小、CI 很宽），只作方向参考。
- 单人单遍 gold（同 v0），无独立第二标注者；时点性主张（Star 数、热榜名次）按 2026-12-17 抓取记，热榜/当日榜单未取到 → unverifiable。
- 推文文本来自 xhome 抓取，部分长推文被截断（如 `2133386699749408881` 截在「• 根据 DOI」）；
  已把截断断句判 unverifiable 并在 gold_note 写明。
- retrieval 臂的语料池（`corpus_batch2.jsonl`，36 docs）仍是「gold evidence URL 池」（oracle-ish），定义同 v0。

## 复现命令

```bash
cd notes/xlinks-20261217/audit
python3 batch2/build_corpus_b2.py && python3 batch2/retrieve_b2.py
python3 retrieve_openweb.py --claims batch2/claims_batch2.jsonl --out-dir batch2/retrieval_openweb --engine parallel --shards 2
python3 run_baselines.py --arm llm_only  --claims batch2/claims_batch2.jsonl --out batch2/runs/llm_only.predictions.jsonl --model opencode-go/deepseek-v4.1-flash --workers 2
python3 run_baselines.py --arm retrieval --claims batch2/claims_batch2.jsonl --retrieval-dir batch2/retrieval --out batch2/runs/retrieval.predictions.jsonl --model opencode-go/deepseek-v4.1-flash --workers 1
python3 score.py --claims batch2/claims_batch2.jsonl --results-dir batch2/results --runs-dir batch2/runs
python3 batch2/supplement.py   # majority baseline + balanced accuracy
```

## 结果（2026-12-17 完成）

三臂各 106/106 条有效预测（0 parse_fail），模型 `opencode-go/deepseek-v4.1-flash`：

| 臂 | verdict 准确率 | balanced acc | 至少一条有效证据 | URL 命中 gold |
|---|---|---|---|---|
| llm_only | 24.5% | 0.317 | 6.6% | 3.0% |
| retrieval（冻结语料 BM25） | 40.6% | 0.593 | 85.8% | 66.3% |
| retrieval_openweb | 36.8% | 0.281 | 95.3% | 29.7% |
| 多数类基线（恒 supported） | 73.6% | 0.250 | — | — |

配对差：retrieval − llm_only +16.0pp [+9.1, +23.6]；openweb − llm_only +12.3pp [+0.9, +23.4]；openweb − retrieval −3.8pp [−16.0, +8.9]（不显著）。

**结论**：v0 的「开放网络检索最好」在 batch2 上不复现（两检索臂排序翻转、差异不显著）；两批共同的只有「检索 > 纯 LLM」。batch2 gold 严重偏向 supported（73.6%），多数类基线高于所有臂，解读须用 balanced accuracy（见 `results/SUMMARY_batch2.md`、`results/supplement.json`）。

复现补充：
- openweb 检索引擎是混合的（parallel 96 / keenable 7 / tavily 3），因 parallel 免费额度 429 后切换补齐；跑 `retrieve_openweb.py --engine parallel` 时 9 条报 429，用 `--retry-errors --engine keenable`（或 tavily）补齐即可。
- openweb 臂 LLM 推理有 14 条 120s 超时，删掉这 14 行（`runs/retrieval_openweb.predictions.v1.jsonl` 是备份）后用 `--workers 1` 重跑补齐，日志 `run_openweb_arm_retry.log`。
- `results/REPORT.md` 里 openweb 臂标签「Exa + web_fetch」是 v0 `score.py` 的旧文案，实际引擎见上（v0 也是混合：parallel 103 / exa 36 / anysearch 2）。


## v2 平衡 gold 版（2026-12-17 21:20）

`claims_batch2_v2.jsonl` = v1 的 106 条不动 + `gold/part_v2.py` 新增 15 条（G107–G121，13 qualified + 2 unsupported，全部用已有 `evidence_deep`）。
新哈希见 `SHA256SUMS_batch2_v2`（`496a5be7…1905d`）。四类分布变为 sup 78 / qual 22 / unsup 4 / unver 17（supported 64.5%），多数类基线 64.5%。
三臂全量重评（`runs_v2/`）：llm_only 22.3%、retrieval 39.7%、openweb 36.4%；balanced accuracy 0.295 / 0.511 / 0.323 vs 多数类 0.250。
详见 `results_v2/SUMMARY_v2.md` 与 `results_v2/REPORT.md`。

v2 的检索与运行：
- 语料：v2 证据 URL 集（39 docs，`corpus_batch2_v2.jsonl`）→ BM25 检索落 `retrieval_v2/`（121 条）；v1 的 106 条中有 18 条 top-3 URL 变化（`retrieval_changed_ids.json`），这 18 条 + 新增 15 条重跑了 retrieval 臂预测（`runs_v2/retrieval` = 旧 88 + 新 33）。
- 新增 15 条 openweb 检索：`retrieval_openweb_v2/`（v1 106 条复用拷贝 + 15 条新抓；0 error），引擎 parallel 111 / keenable 7 / tavily 3。
- llm_only 臂：旧 106 条预测复用，仅跑 15 条新 claim。


## v2 盲标一致性 & v3（2026-12-17 21:41）

- 盲标（另一模型实例、只看 claim+推文+evidence_deep）：`blind_annotation_prompt.md`、`blind_sample_v2.jsonl`（36 条）、`blind_annotation_b.jsonl`、`agreement_v2.py`、`results_v2/agreement.json`、`results_v2/AGREEMENT.md`。
  结果：总体一致率 **69.4%**（25/36）、κ=0.586；**v1 抽样 19/21=90.5%**、**v2 新增 6/15=40%**；条件 19/21。→ v1 gold 稳，v2 的「强读法」qualified 有 8 条被 B 判 unsupported。
- `claims_batch2_v3.jsonl`（sha256 `d7f678fe…ffb7b`，`SHA256SUMS_batch2_v3`）= v2 121 条不动 + `gold/part_v3.py` 5 条（G122–G126：2 unsupported + 3 qualified）。分布 sup 78 / qual 25 / unsup 6 / unver 17（supported 61.9%）。
  v3 三臂（`runs_v3/`，126/126 有效）：llm 21.4%、retrieval **39.7%**、openweb 35.7%；balanced 0.291 / **0.493** / 0.301 vs 多数类 0.250。
  语料同 v2（39 docs）；`retrieval_v3/` 与 `retrieval_openweb_v3/` 均 = v2 的 121 条复用 + 5 条新算/新抓（引擎 parallel 116 / keenable 7 / tavily 3，0 error）。
  详见 `results_v3/SUMMARY_v3.md`、`results_v3/REPORT.md`。
- 「再补 6–8 条 unsupported」实际只找到 2 条可独立成立（G122 t14 归属、G123 t19 数字），其余 3 条为 qualified；原因与依据见 `results_v3/SUMMARY_v3.md` 末节。


## v2.1 / v3.1（2026-12-17 21:47，按第二标注者裁定改判 8 条）

- `claims_batch2_v2_1.jsonl`（sha256 `8e7ea39ee931e6506b3312c157965cf6b385a0100702f3438acb1ad8cae22651`）= v2 不动、仅把 8 条争议项（G108 G109 G110 G113 G115 G116 G118 G119）qualified→unsupported（`reclassify_v21.py`）；分布 sup 78 / qual 14 / unsup 12 / unver 17。
- 与盲标 B 的一致性：**33/36 = 91.7%、κ=0.884**（v2 为 69.4%、0.586）；余 3 条分歧 G047/G073/G120 不改。见 `results_v2/AGREEMENT.md` 末节、`results_v2_1/agreement.json`。
- 三臂重评（预测 `runs_v2/` 原样复用、只重评分，`results_v2_1/`）：llm 24.8% / retrieval **45.5%** / openweb 36.4%；balanced 0.380 / **0.564** / 0.342；ret−llm +20.7pp [+13.1,+28.4]、ow−llm +11.6pp [+2.7,+21.0]、ow−ret −9.1pp [−20.0,+2.5]。
- 同步 `claims_batch2_v3_1.jsonl`（126 条，sha256 `540b56af2743f6a0c602e146cbaacdfb1dd853397e02705a74a2f4fc303ef77e`，`results_v3_1/`）：llm 23.8% / ret 45.2% / ow 35.7%。
- 说明：retrieval 臂在那 8 条上原本就判 unsupported，改判后其 unsupported 召回 0.833、acc 升到 45.5%——优势部分来自对强读法的否定判断。
- 详见 `results_v2_1/SUMMARY_v2_1.md`。


## 全量盲标（v3.1，2026-12-17 22:37）

`blind_sample_v3_1_full.jsonl`（126 条）+ 同一盲标者的两轮标注合并 `blind_annotation_b_full.jsonl` → `results_v3_1/agreement_full.json`、`results_v3_1/AGREEMENT_FULL.md`。
**全量 verdict 一致率 115/126 = 91.3%，κ=0.845（≥0.8）**；条件 28/31。
按 gold 类：supported 97.4%、qualified 70.6%、unsupported 85.7%、unverifiable 88.2%。按批次：v1 106 条 93.4%、v2 新增 14 条 93.3%、**v3 新增 5 条仅 2/5**（争议 G122/G124/G126）。
11 条分歧见 AGREEMENT_FULL.md。→ v3.1 的 5 条新 claim 仍不稳固，报告主结果仍用 v2.1；若用 126 条，需先按 B 改判 G122/G124/G126。


## v3.2（2026-12-17 22:45，按全量盲标改判 G122/G124/G126）

`claims_batch2_v3_2.jsonl`（126 条，sha256 `9ea6eafb9019460a566183ba7d003b541501263546a1c543821677c123c28352`，`SHA256SUMS_batch2_v3_2`）：G122 unsupported→qualified、G124 qualified→unsupported、G126 qualified→unsupported（`reclassify_v32.py`）。
分布 sup 78 / qual 16 / unsup 15 / unver 17；全量盲标一致率 **118/126 = 93.7%、κ=0.888**（v3.1 为 91.3%/0.845），余 8 条分歧（G022 G043 G047 G073 G090 G102 G105 G120）不改。
三臂（`results_v3_2/`，预测复用 `runs_v3/`）：llm 24.6% / retrieval **44.4%** / openweb 37.3%；balanced 0.376 / **0.527** / 0.363 vs 多数类 0.250；
ret−llm +19.8pp [+13.0,+26.7]、ow−llm +12.7pp [+4.0,+21.6]、ow−ret −7.1pp [−17.9,+4.1]。详见 `results_v3_2/SUMMARY_v3_2.md`。


## 主结果定稿（2026-12-17 22:50）

**双主结果**：
- 主 gold：`claims_batch2_v2_1.jsonl`（121 条，sha 8e7ea39e…2651）——盲标 36 条 κ=0.884。三臂：llm_only 24.8%、retrieval **45.5%**、retrieval_openweb 36.4%；balanced 0.380 / 0.564 / 0.342；ret−llm +20.7pp [+13.1,+28.4]、ow−llm +11.6pp [+2.7,+21.0]、ow−ret −9.1pp [−20.0,+2.5]。
- 扩展 gold：`claims_batch2_v3_2.jsonl`（126 条，sha 9ea6eafb…8352）——全量盲标 κ=0.888。三臂：llm_only 24.6%、retrieval **44.4%**、retrieval_openweb 37.3%；balanced 0.376 / 0.527 / 0.363；ret−llm +19.8pp [+13.0,+26.7]、ow−llm +12.7pp [+4.0,+21.6]、ow−ret −7.1pp [−17.9,+4.1]。

**结论（两版一致）**：检索 > 无检索且显著；冻结语料 BM25 检索 > 开放网络检索（差 −7~−9pp，CI 跨 0）；v0 的「openweb 最好」在 batch2 不复现。「检索 > 纯 LLM」是两批共同成立的唯一结论。
**必带限制**：多数类基线 61.9–64.5% 高于所有臂的 4 类准确率（同时报 balanced accuracy）；条件召回为关键词口径、不可跨版本比；retrieval 语料为 gold-URL 池（oracle-ish）；第二标注者为模型实例非人工；时点数字按 2026-12-17 抓取。详见 `notes/2026-12-17-证据链审计batch2-结论与限制.md`。
