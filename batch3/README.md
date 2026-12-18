# Batch-3 复现集：第三批推文（22 条）· 131 条 gold 子主张

- 目的：在 v0（34 推文 / 141 条）与 batch2（22 推文 / 106→126 条，v2.1/v3.2 主结果）之后，换第三批新推文再跑一次同样的三臂，看「检索 > 纯 LLM、且 openweb 未必最好」是否第三次成立。
- 选推文：从 `notes/xhome-20261217/tweets.json` + `tweets-2.json` 的 370 条去重推文中剔除已用（v0 34 + batch2 22），按 AI 工具/GitHub 开源/论文/模型主题、热度与可核实性人工选 22 条（`tweets.jsonl`，行号即 tweet_no 1–22）。
- 证据：`collect_evidence.py`（与 batch2 相同，dsh-free-search stdio MCP engine=parallel，6 结果 + 抓 3 页）→ `evidence/<id>.json`；`deepen_evidence.py` 同款深抓（35k 窗口）→ `evidence_deep/<id>.json`（本轮 66 页，1 页 0 字符，其余有正文）。
- gold：由 4 个并行子代理按 `../SCHEMA.md`（§6 v1 判据）读 `evidence_deep` 写成 `gold/part_{a,b,c,d}.py`，`build_gold.py` 生成 `claims_batch3.jsonl`，`validate_batch3.py` 校验 PASS。共 **131 条**（22 条推文，每条 5–6 条）：supported 65 / qualified 35 / unverifiable 29 / unsupported 2。
- 已知证据缺口：tweet 6（aleph-tx，2133107948809527737）的搜索引擎结果不相关，6 条 claim 全部 unverifiable、evidence 为空；tweet 10 两张截图的画面描述 2 条 unverifiable；若干截断句 unverifiable。

## 三臂

- `llm_only`：仅 claim 文本。
- `retrieval`：BM25 over `corpus_batch3.jsonl`（47 docs = gold 证据 URL 池，oracle-ish）→ `retrieval/`（131 条）。
- `retrieval_openweb`：`retrieve_openweb.py --claims batch3/claims_batch3.jsonl --out-dir batch3/retrieval_openweb --engine parallel --shards 2` → `retrieval_openweb/`。
- 模型：`opencode-go/deepseek-v4.1-flash`，local gateway；`runs/{llm_only,retrieval,retrieval_openweb}.predictions.jsonl`。
- 评分：`python3 score.py --claims batch3/claims_batch3.jsonl --results-dir batch3/results --runs-dir batch3/runs`；`supplement.py` 给多数类基线与 balanced accuracy。
- 盲标：`blind_sample_b3.jsonl`（36 条分层样本）、`blind_annotation_prompt.md`、`blind_annotation_b.jsonl`、`agreement_v2.py`（从 batch2 拷贝指向 batch3 的路径）。

## 目录

`tweets.jsonl` · `evidence/` · `evidence_deep/` · `gold/part_*.py` · `claims_batch3.jsonl`（sha256 `ae3a351a…f01c`）· `SHA256SUMS_batch3` · `corpus_batch3.jsonl` · `retrieval/` · `retrieval_openweb/` · `runs/` · `results/` · `blind_*`

（结果与限制在 `results/SUMMARY_batch3.md`，待三臂与盲标跑完后补。）

## 结果（2026-12-17 23:58）

三臂 131/131 有效（0 parse_fail）：llm_only 24.4%、retrieval **45.8%**、retrieval_openweb 38.9%；balanced 0.255 / **0.647** / 0.457（多数类 49.6%、0.250）；ret−llm +21.4pp [+12.3,+30.3]、ow−llm +14.5pp [+4.6,+25.2]、ow−ret −6.9pp [−17.6,+3.8]（不显著）。
盲标 36 条：一致率 86.1%、κ=0.803，条件 20/21。详见 `results/SUMMARY_batch3.md`、`AGREEMENT.md`。

## v2（2026-12-18）：tweet 6 补抓 + gold 复核 + 全量盲标

- **tweet 6（aleph-tx）证据补抓**：找到 `github.com/AlephTX/aleph-tx`（仓库页 / commits 页 / README / LICENSE(MIT) / AGENTS.md / GitHub API 790 条 commit 列表）追加进 `evidence_deep/2133107948809527737.json`。`gold/part_v2_t6.py` 复核 6 条：B3031 unverifiable→**qualified**（CLAUDE.md/.claude hooks、Aleph (AI Agent) 155 次提交、137 条提交信息含 Claude；但未说明模型型号/范围）、B3034/B3035 unverifiable→**supported**（公开仓库、永续合约执行/研究基础设施、MIT）；B3030/B3032/B3033 仍 unverifiable。`build_gold_v2.py` → **`claims_batch3_v2.jsonl`（sha256 `e83e619b…a7be`）**；v1 `claims_batch3.jsonl`（`ae3a351a…f01c`）冻结保留。gold 分布 67/36/26/2（supported 51.1%）。
- **重算**：`corpus_batch3_v2.jsonl` 52 docs → `retrieval_v2/`；retrieval 臂整批重跑（`runs_v2/`，24/131 检索命中变化 → 29/131 预测变化）；openweb 仅重查并重跑 t6 6 条（1 条变化：B3035→supported）；llm_only 沿用 v1 预测。三臂 131/131 有效：**llm_only 22.1% / retrieval 42.7% / retrieval_openweb 37.4%**；balanced 0.253 / **0.502** / 0.440（多数类 51.1%、0.250）；ret−llm +20.6pp [+12.2,+29.5]、ow−llm +15.3pp [+5.3,+25.8]、ow−ret −5.3pp [−16.0,+5.3]（不显著）。详见 `results_v2/SUMMARY_batch3_v2.md`、`results_v2/`。
- **全量盲标（131 条，v2 gold）**：两半（65+66）由两个并行子代理盲标 → `blind_sample_b3_full*.jsonl`、`blind_annotation_b_full_part{1,2}.jsonl`、`blind_annotation_b_full.jsonl`；一致率 **80.2%、κ=0.674（<0.8，未过线）**，条件 39/57，26 条分歧（qualified→supported 13 条为主）。详见 `AGREEMENT_FULL.md`、`agreement_full.json`。旧 36 条样本的 κ=0.803 是 v1 gold/旧证据口径，不作现行一致性口径。

## v2.1（2026-12-18 09:16）：26 条全量盲标分歧复核改判

- `reclassify_v2_1.py`：复核 26 条分歧 → 采纳 17 条（8 条 qualified→supported、4 条 qualified→unsupported、2 条 unverifiable→qualified、2 条 qualified→unverifiable、1 条 unverifiable→supported），保留 9 条 gold；逐条理由 `DECISIONS_v2_1.md`。**`claims_batch3_v2_1.jsonl`（sha256 `cf84221c…b4ec`）**；v2 冻结保留。
- 预测复用 `runs_v2/`（claim 文本未变），仅重评分：**llm_only 22.9% / retrieval 39.7% / retrieval_openweb 32.1%**；balanced 0.313 / **0.586** / 0.313（多数类 58.0% / 0.250）；ret−llm +16.8pp [+8.4,+25.4]、ow−llm +9.2pp [+0.0,+19.1]（临界）、ow−ret −7.6pp [−17.6,+3.1]（不显著）。见 `results_v2_1/SUMMARY_batch3_v2_1.md`。
- 一致性 v2.1：122/131 = 93.1%，**κ=0.882**；余 9 条分歧（`agreement_full_v2_1.json`）。

## v2.2（2026-12-18）：9 条保留分歧按第三标注多数票重议

- 第三标注者：Qwen4-35B-A3B（9/9）× Kimi-K3.1-Pro（7/9，B3031 503 / B3104 502 失败），见 `THIRD_ANNOTATOR_KEPT9.md`。
- `reclassify_v2_2.py`：按 {v2.1 gold, B, Qwen, Kimi} 多数票（平票保留 gold）→ **翻判 6 条**：B3031、B3129 qualified→supported；B3071、B3105、B3116 supported→qualified；B3069 unverifiable→unsupported；保留 3 条：B3010（2:2）、B3012、B3104。逐条见 `DECISIONS_v2_2.md`。
- **`claims_batch3_v2_2.jsonl`（sha256 `bda57953…d8fb`）**；v2.1/v2/v1 冻结。gold 分布 75/26/6/24（多数类 57.3%）。
- 预测复用 `runs_v2/`，重评分：**llm_only 22.9% / retrieval 42.0% / retrieval_openweb 32.1%**；balanced 0.314 / **0.611** / 0.313（多数类 0.250）；ret−llm +19.1pp [+11.4,+27.3]、ow−llm +9.2pp [+0.0,+18.5]、ow−ret −9.9pp [−19.9,+0.0]（后两者临界）。见 `results_v2_2/SUMMARY_batch3_v2_2.md`。
- 一致性 v2.2：127/131 = 96.9%，**κ=0.948**；余 4 条分歧（`agreement_full_v2_2.json`）。这是选择性复核，不是独立一致性。

## v2.3（2026-12-18 12:27）：4 条剩余分歧的第四标注（MiniMax-M4）

- `third_annotator_kept4_minimax.py`（`trae-cn/minimax-m4-max`，与 Qwen/Kimi 不同模型家族）→ `third_annotator_kept4_minimax.jsonl`（4/4）；逐条见 `DECISIONS_v2_3.md`。
- 结果：MiniMax 与 v2.2 gold 一致 3/4（B3010、B3012、B3069），与盲标 B 一致 0/4，与两者都不一致 1 条（B3104：MiniMax unverifiable，gold qualified，B supported）。严格多数规则下**翻判 0 条、保留 4 条**。
- **`claims_batch3_v2_3.jsonl`（sha256 `40a02a9d1a87bd2e936df3c198a987397397a6852e9a9265ba81523bc7a9ee2e`）** = v2.2 判定 + 4 条 `fourth_annotator_vote` 字段；validate PASS；与 B 的 κ=0.948（127/131）不变；三臂结果不变（复用 `runs_v2/` 与 `results_v2_2/`）。
- 第四标注者也是模型实例，不是人。
