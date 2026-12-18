# Batch-4 复现集：第四批推文（22 条，非工具类：新闻 / 报告 / 观点）· 132 条 gold

- 目的：在 v0、batch2、batch3 之后，换一批**非工具类**推文（新闻/报告/观点，不是开源工具或 repo 推荐）做第四次三臂复现 + 全量盲标。
- 选推文：从 `notes/xhome-20261217/tweets.json` + `tweets-2.json` 去重后剔除已用 78 条（v0 34 + batch2 22 + batch3 22），按「新闻/报告/观点、可核实性、热度」人工选 22 条 → `tweets.jsonl`（tweet_no 1–22）。主题含 CertiK 报告、NeurIPS 观点、AI 科研报告、Anthropic 访谈、Nature 超导、Atlassian AI SDLC、Cisco CVSS 10 等。
- 证据：`collect_evidence.py`（dsh-free-search parallel，6 结果 + 抓 3 页）→ `evidence/<tweet_id>.json`（22/22 完成）；`deepen_evidence.py`（35k 窗口，代理优先）→ `evidence_deep/`（22 文件；每文件 2–3 页有正文）。薄证据：tweet 21（两条 36kr 被安全验证壳挡，仅 1 篇可用）、tweet 10（三页均未含『正方形』论证）、tweet 8（MITTR 页空）。
- gold：4 个并行子代理按 `gold_prompt.md`（SCHEMA §6）写成 `gold/part_{a,b,c,d}.py`（36+30+36+30=132 条，每条推文 6 条），`build_gold.py` → **`claims_batch4.jsonl`**（sha256 `d1824e56…a33b`），`validate_batch4.py` PASS。分布：**supported 74 / qualified 26 / unsupported 4 / unverifiable 28**（多数类 56.1%）；带条件 53 条 / 67 项；12 条无 evidence。
- 一致性：全量盲标 132 条（part1 66 + part2 66，两个并行子代理）合并 `blind_annotation_b_full.jsonl` → `agreement_full.json`、`AGREEMENT_FULL.md`：**一致率 82.6%（109/132），Cohen κ=0.697**，条件命中 36/67；23 条分歧（qualified→supported 13 为主）。

## 三臂

- `llm_only`：仅 claim 文本 → `runs/llm_only.predictions.jsonl`（132/132，0 parse_fail）。
- `retrieval`：BM25 over `corpus_batch4.jsonl`（55 docs = gold 证据 URL 池，oracle-ish）→ `retrieval/`（132 条，0 zero-hit）→ `runs/retrieval.predictions.jsonl`。
- `retrieval_openweb`：`retrieve_openweb.py --claims batch4/claims_batch4.jsonl --out-dir batch4/retrieval_openweb --engine parallel --shards 2`；parallel 前 76 条成功、后 56 条 429 → `--engine exa --retry-errors` 补齐 → `retrieval_openweb/`（132 条，0 error，**引擎混合 parallel 76 / exa 56**）→ `runs/retrieval_openweb.predictions.jsonl`。
- 模型：`opencode-go/deepseek-v4.1-flash`；`runs/` 三臂 132/132 有效。
- 评分：`python3 score.py --claims batch4/claims_batch4.jsonl --results-dir batch4/results --runs-dir batch4/runs`；`batch4/supplement.py` 给多数类与 balanced accuracy。

## 结果（2026-12-18 09:57）

| 指标 | llm_only | retrieval（BM25 55 docs） | retrieval_openweb |
|---|---|---|---|
| verdict 准确率（4 类） | 23.5% [14.4,32.6] | **47.0%** [35.6,58.3] | 44.7% [37.1,52.3] |
| balanced accuracy | 0.314 | **0.511** | 0.454 |
| 至少一条有效证据的 claim 比例 | 2.3% | 79.5% | 97.0% |
| 给出的 URL 命中 gold 证据的比例 | 0.0% | 75.0% | 24.2% |
| 证据链接有效率 | 100.0% | 100.0% | 94.1% |
| 条件遗漏召回（micro，关键词口径） | 58.2% | 67.2% | 65.7% |
| 多数类基线 | **56.1%**（0.250 balanced） | | |

配对差（按推文聚类 bootstrap 2000 次，95% CI）：retrieval − llm +23.5pp [+13.6,+33.3]（显著）；openweb − llm +21.2pp [+10.6,+31.8]（显著）；openweb − retrieval −2.3pp [−12.1,+7.6]（不显著）。

**判定**：「检索 > 纯 LLM」第四次成立；「openweb 最好」仍未复现（BM25 略高但不显著）。多数类基线 56.1% 高于三臂 4 类准确率；balanced accuracy 下 retrieval 0.511 最高（majority 0.250）。

## 限制

- **openweb 引擎混合**：parallel 76 条 + exa 56 条（parallel 429 重试后换 exa）；与 batch3（全 parallel）不完全同质。
- 非工具类推文观点类多 → unverifiable 28/132；gold 由子代理起草、汇总，未逐条人工复核；盲标 κ=0.697 < 0.8（23 条分歧），第二标注者是模型实例而非人，**未做改判**。
- 薄证据 tweet 10 / 21 / 8；部分为二手媒体（如 tweet 19/20/22 一手论文/官方公告页不在快照中）。
- 条件召回关键词口径、跨批不可比；retrieval 语料 gold-URL 池（oracle-ish）；单模型单次运行；时点数字按 2026-12-17/18 抓取。

## 文件

`tweets.jsonl` · `evidence/` · `evidence_deep/` · `gold/part_{a,b,c,d}.py` · `gold_prompt.md` · `claims_batch4.jsonl` · `SHA256SUMS_batch4` · `corpus_batch4.jsonl` · `retrieval/` · `retrieval_openweb/` · `runs/` · `results/{REPORT.md,metrics.json,supplement.json,SUMMARY_batch4.md}` · `blind_sample_b4_full*.jsonl` · `blind_annotation_b_full_part{1,2}.jsonl` · `blind_annotation_b_full.jsonl` · `agreement_full.json` · `AGREEMENT_FULL.md` · `build_blind_sample.py` · `build_gold.py` · `build_corpus_b4.py` · `retrieve_b4.py` · `validate_batch4.py` · `supplement.py`。

## v2（2026-12-18）：23 条盲标分歧复核改判

- `reclassify_v2.py`：复核 23 条盲标分歧 → 采纳 7 条（6 条 qualified→supported：B4022、B4028、B4049、B4051、B4052、B4110；1 条 supported→qualified：B4014），保留 16 条；逐条理由 `DECISIONS_v2.md`。
- **`claims_batch4_v2.jsonl`（sha256 `d36ab990…1722`）**；v1 冻结保留。gold 分布 79/21/4/28（多数类 59.8%）。
- 预测复用 `runs/`，重评分：**llm_only 23.5% / retrieval 48.5% / retrieval_openweb 44.7%**；balanced 0.316 / **0.529** / 0.459（多数类 0.250）；ret−llm +25.0pp [+14.4,+36.4]、ow−llm +21.2pp [+9.8,+32.6]、ow−ret −3.8pp [−15.2,+6.8]（不显著）。见 `results_v2/SUMMARY_batch4_v2.md`。
- 一致性 v2：116/132 = 87.9%，**κ=0.782**（仍 < 0.8）；余 16 条分歧（`agreement_full_v2.json`）。选择性复核，不是独立一致性。

## 第三标注（2026-12-18 11:32）：16 条保留分歧

- `third_annotator_kept16_qwen.py`（Qwen4-35B-A3B，与 batch3 kept9 同款提示词/证据口径）→ `third_annotator_kept16_qwen.jsonl`（16/16）、`third_annotator_kept16_agreement.json`、`THIRD_ANNOTATOR_KEPT16.md`。
- Qwen 与 v2 gold 一致 6/16（37.5%，κ=0.09），与盲标 B 一致 7/16（43.8%，κ=0.25），与两者都不一致 3/16。
- 多数票预演（{v2 gold, B, Qwen}，strict majority，平票保留 gold）：**7 条翻判、9 条保留**；7 条翻判全部与 B 一致（B4002→supported、B4007→unverifiable、B4035→qualified、B4072→unsupported、B4074→unverifiable、B4085→supported、B4116→supported）——batch4 与 batch3 一样，第三标注多数票倾向 B。
- **未生成 batch4 v3**；gold 仍为 `claims_batch4_v2.jsonl`，以上是预演。

## v3（2026-12-18 11:42）：16 条保留分歧按三标多数票改判

- `reclassify_v3.py`：{v2 gold, B, Qwen} 三票多数（2/3 才翻；三票各一保留 gold）→ 翻判 7 条（B4002、B4085、B4116 qualified→supported；B4007 supported→unverifiable；B4035 unverifiable→qualified；B4072 unverifiable→unsupported；B4074 qualified→unverifiable），保留 9 条；逐条 `DECISIONS_v3.md`。
- **`claims_batch4_v3.jsonl`（sha256 `295f589e…05f5`）**；v2 冻结保留。gold 分布 81/18/5/28（多数类 61.4%）。
- 预测复用 `runs/`，重评分：**llm_only 23.5% / retrieval 47.0% / retrieval_openweb 45.5%**；balanced 0.305 / 0.484 / **0.492**（多数类 0.250）；ret−llm +23.5pp [+12.9,+34.8]、ow−llm +22.0pp [+7.6,+36.4]、ow−ret −1.5pp [−13.6,+9.8]（不显著）。见 `results_v3/SUMMARY_batch4_v3.md`。
- 一致性 v3：123/132 = 93.2%，**κ=0.876**；余 9 条分歧（`agreement_full_v3.json`）。选择性复核，不是独立一致性。
