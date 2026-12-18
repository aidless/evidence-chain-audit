# AI 研究主张证据链审计 · v0（方向② A + B + C 扩展）

**Public artifact:** <https://github.com/aidless/evidence-chain-audit> · **Paper:** *Retrieval Augments, but Does Not Replace, Verification: A Four-Batch Audit of Evidence Chains for Social-Media Research Claims*（`paper/main_preprint.pdf`；TMLR 匿名投稿版 `paper/main.pdf`）。

## 当前状态（2026-12-18 发布快照，覆盖下文 v0 时的早期结论）

> 以下各节按时间记录 v0 → batch4 的过程。**现行 gold 是 batch3 v2.3 与 batch4 v3**；本文开头 v0 段落的数字（18.4/28.4/40.4 等）仅代表 v0 阶段，已被 v1 与后续三批取代。

三臂 verdict 准确率（顺序：纯 LLM / 冻结语料检索 / 开放网络检索），括号外为 raw accuracy、表中第三列为 balanced accuracy（4 类宏平均召回）：

| gold 版本 | n | 多数类基线 | 三臂准确率（llm / retrieval / openweb） | balanced accuracy（llm / retrieval / openweb） |
|---|---|---|---|---|
| v0 v1 | 141 | 35.5% (50/141) | 19.1 / 28.4 / 41.8 | 0.301 / 0.381 / 0.405 |
| batch2 v2.1 | 121 | 64.5% (78/121) | 24.8 / 45.5 / 36.4 | 0.380 / 0.564 / 0.342 |
| batch2 v3.2 | 126 | 61.9% (78/126) | 24.6 / 44.4 / 37.3 | 0.376 / 0.527 / 0.363 |
| batch3 v2.2 = v2.3 | 131 | 57.3% (75/131) | 22.9 / 42.0 / 32.1 | 0.314 / 0.611 / 0.313 |
| batch4 v3 | 132 | 61.4% (81/132) | 23.5 / 47.0 / 45.5 | 0.305 / 0.484 / 0.492 |

必读限制：gold 由 4 个子代理起草、非人类专家标注，第二/第三/第四标注者都是模型实例；单模型单次运行无方差估计；多数类基线高于多数设定下的三臂 raw accuracy，跨批比较请看 balanced accuracy；冻结检索的语料就是 gold 证据池（oracle-ish），不能当检索能力；condition recall 为关键词口径；开放网络检索引擎为混合引擎；时点数字为 2026-12-17/18，来源推文为 2026-12-16/17。详见各 batch 的 `README.md` 与 `results_*/SUMMARY*.md`。

## 目录（顶层）

`claims*.jsonl`（gold 主张）· `gold/` · `corpus.jsonl`（v0 冻结语料）· `retrieval/`、`retrieval_openweb/`（检索证据）· `runs/`（三臂预测）· `results*/` · `batch2/`、`batch3/`、`batch4/`（后续三批复现集，各自带 claims、证据、decisions、results 与 SHA256 清单）· `figures/` · `paper/`（TMLR LaTeX 源与 PDF）· `score.py`、`run_baselines.py`、`retrieve*.py`、`validate.py`。

## License

MIT（见 `LICENSE`）。证据快照转引自公开 X/Twitter 帖子，仅用于复核审计判定。

---

把 `notes/xlinks-20261217/` 的 34 条推文深研做成可复现的「主张级」审计数据集与三臂 baseline。
**不新增任何未核实来源**：gold 的 evidence URL 均来自原深研报告已核对的链接。

## 结论（一句）

v0 gold 141 条 / 34 推文；三臂 verdict 准确率 **纯 LLM 18.4% → 冻结语料检索 28.4% → 开放网络检索 40.4%**
（openweb−llm_only +22.0pp [10.6, 33.1]；openweb−冻结检索 +12.1pp [2.0, 21.8]）——
**开放网络检索没有让增益衰减，反而更高**（但 gold 证据 URL 命中率从 50.8% 降到 15.6%）。
C：30 条分歧复核发现 **qualified 判据确有宽松泛化（2/15，13.3%）**，已修订为 `claims_v1.jsonl`
（D09、A23 → supported），v1 下 openweb 准确率 41.8%。

## 交付物

| 文件 | 内容 |
|---|---|
| `claims.jsonl` | **141 条 v0 gold 子主张**（34 推文；verdict / 放大类型 / 被省略条件 / 一手证据 URL） |
| `claims_v1.jsonl` | v1：D09、A23 改判 supported（带 `revised_from`）；其余同 v0 |
| `gold/A.jsonl … F.jsonl` | 按主题拆分的源文件（claims.jsonl 由它们拼接） |
| `SCHEMA.md` | 标注规范 + **§6 v1 复核修订**（实质性门槛、边界规则） |
| `SHA256SUMS` / `SHA256SUMS_v1` | v0 / v1 冻结哈希 |
| `corpus.jsonl` | 73 个已核实 URL 的冻结快照（检索库；68 个抓到正文） |
| `retrieval/<id>.json` | v0 检索臂：BM25 top-3（冻结） |
| `retrieve_openweb.py` + `retrieval_openweb/<id>.json` | **B 开放网络检索**：dsh-free-search stdio MCP（真实搜索引擎：parallel 103 / exa 36 / anysearch 2）→ 5.9 条结果/claim、259 个可读页面 |
| `run_baselines.py` | baseline 运行器（三臂同 prompt/schema/预算，只换证据块；`--retrieval-dir` 切换检索源） |
| `runs/llm_only.predictions.jsonl`、`runs/retrieval.predictions.jsonl`、`runs/retrieval_openweb.predictions.jsonl` | 三臂逐条预测（原始输出、usage、耗时） |
| `results/REPORT.md` + `results/metrics.json` | **主表 + 误判类别 + 各放大类型错误率 + 混淆矩阵 + 配对差 CI**（gold v0） |
| `results_v1/REPORT.md` + `results_v1/metrics.json` | 同上（gold v1） |
| `results/review30.selected.jsonl` / `.decisions.jsonl` / `review30.md` | **C 30 条分歧样本复核**：逐条归因、决定、判据修订 |
| `score.py` / `validate.py` / `build_corpus.py` / `retrieve.py` / `select_review30.py` | 评分、校验、建库、检索、抽样脚本 |

## 数据概览（v0）

- 141 条子主张，34 条推文；主题：JEPA 29 / 具身 18 / 安全 21 / 科学金融 13 / 副业变现 24 / 资源职业 36。
- verdict：supported 47、qualified 52、unsupported 25、unverifiable 17。
- 94 条被省略条件；122 条带 evidence URL（去重 73 个）。
- 放大类型：condition_omission 35、unsourced 21、evidence_substitution 19、absolute_overclaim 12、
  definition_stretch 9、attribution_mismatch 8、temporal_misrepresentation 5、feasibility_omission 4、
  protocol_mismatch 3、base_rate_neglect 2、anecdote_generalization 1。

## 主表（gold v0，详见 `results/REPORT.md`）

模型 `opencode-go/deepseek-v4.1-flash`（各臂同模型、同 prompt、`max_tokens=2600`）；CI = 按推文聚类 bootstrap 2000 次。

| 指标 | 纯 LLM | 冻结语料检索（BM25 top-3） | 开放网络检索（B） |
|---|---|---|---|
| verdict 准确率（4 类） | 18.4% [11.0, 27.6] | 28.4% [20.7, 36.9] | 40.4% [32.0, 49.7] |
| 条件遗漏召回（micro） | 44.7% [34.1, 55.6] | 46.8% [38.5, 55.8] | 52.1% [40.9, 63.4] |
| 条件遗漏召回（qualified 子集） | 32.7% [20.9, 45.5] | 38.5% [24.6, 55.6] | 55.8% [42.5, 70.2] |
| 证据链接有效率（URL micro） | 93.8% [80.0, 100.0] | 100.0% [100.0, 100.0] | 94.8% [91.5, 97.8] |
| 至少一条有效证据的 claim 比例 | 6.4% | 63.8% | 93.6% |
| URL 命中 gold 证据的比例 | 2.5% | 50.8% | 15.6% |

配对差：openweb−llm_only verdict **+22.0pp [10.6, 33.1]**；openweb−retrieval **+12.1pp [2.0, 21.8]**；
openweb−retrieval 的 gold URL 命中 **−35.2pp [−47.6, −24.4]**（开放网络找到的是别的来源，未必是 gold 记的那一条）。
v1（2 条改判）：llm_only 19.1% / retrieval 28.4% / openweb 41.8%，结论方向不变（见 `results_v1/`）。

## C · 30 条分歧复核（详见 `results/review30.md`）

- 抽样：S1 gold=qualified 15（边界优先）+ S2 gold=supported 8 + S3 unsupported/unverifiable 7；seed 20261217。
- 归因：gold_ok_model_missed 18、rubric_boundary 7、gold_ok_model_overqualified 3、**gold_overqualified 2**。
- 改判：D09、A23 → supported（把「核实者未知」与「方法细节」当成省略条件）。→ `claims_v1.jsonl`。
- 判据修订写入 `SCHEMA.md §6`：实质性门槛三问；未知≠遗漏；方法细节≠遗漏；观点→unverifiable；
  无出处→unverifiable；建议类不纳入；时点主张写检查日期。

## 复现命令

```bash
cd notes/xlinks-20261217/audit
sha256sum -c SHA256SUMS && sha256sum -c SHA256SUMS_v1
python3 validate.py                                     # gold v0 完整性（exit 0）
python3 build_corpus.py && python3 retrieve.py          # v0 冻结检索（已存在则跳过）
python3 run_baselines.py --arm llm_only --model opencode-go/deepseek-v4.1-flash --workers 3
python3 run_baselines.py --arm retrieval --model opencode-go/deepseek-v4.1-flash --workers 3
# B：开放网络检索（dsh-free-search stdio MCP；引擎 exa→parallel→anysearch 回退；页面用 curl 抓）
python3 retrieve_openweb.py --shards 3 --engine exa
python3 retrieve_openweb.py --shards 2 --engine parallel --retry-errors
python3 run_baselines.py --arm retrieval --retrieval-dir retrieval_openweb \
    --model opencode-go/deepseek-v4.1-flash --workers 3 --out runs/retrieval_openweb.predictions.jsonl
python3 score.py                                        # → results/REPORT.md, results/metrics.json
# C：抽样与复核（决策文件为人工判读产物）
python3 select_review30.py
python3 score.py --claims claims_v1.jsonl --results-dir results_v1
```

- 网关 `http://127.0.0.1:3425/v1/chat/completions`（本机 magpie gateway；`--base-url` 可改）；该网关不接受
  `temperature` 参数（强制 1），重跑有随机波动。
- 三臂 prompt 见 `run_baselines.py` `SYSTEM`/`build_prompt`：同一 system prompt、同一 schema、`max_tokens=2600`，
  只有证据块不同（无证据 / BM25 摘录 3 条 / 开放网络摘录 3 条）。
- 重跑时脚本只补齐缺失 id；要重算先删对应 `runs/*.predictions.jsonl`。

## 限制（v0/v1 必读）

1. **单人单遍 gold**：从已有深研报告抽取，未做两人/两法一致性（B 方案的 ≥0.8 门槛未做）。
2. **冻结语料检索是上界友好**：`corpus.jsonl` = gold evidence 池；B 的开放网络检索则只用 claim 文本查询、
   不碰 gold URL，检索到的来源更杂（含二手/媒体），所以 gold URL 命中率低但 verdict 准确率反而更高。
3. **B 的检索并不总是稳定**：开放网络检索实测触发过 Exa 429 / AnySearch 402，按「exa→parallel→anysearch」
   回退补齐；最终 141/141 无 error。`web_fetch` 由自写 curl 抓取（直连→本机代理），仅 1 条 claim 无可用页面。
4. **条件遗漏召回是关键词匹配**（宽松版把 reason 计入，严格版只看 omitted_conditions 字段），会高估「真的说到了条件」。
5. **30 条复核是作者自判**（非独立标注），宽松率 2/15 样本小、CI 宽，仅作判据修订的提示。
6. v1 只改了 2 条（D09、A23）；其余边界样本（观点/建议类、无出处 vs 事实错误、时点主张）保留 gold 判断，
   以 `SCHEMA.md §6` 的边界规则约束。

## 第二批复现集（batch2，2026-12-17）

同一套 SCHEMA v1 判据下换 22 条推文 / 106 条 gold 子主张重跑三臂，见 `batch2/README.md` 与 `batch2/results/SUMMARY_batch2.md`。
结论一句话：两批都显示「检索 > 纯 LLM」，但 v0 的「开放网络检索最好」在 batch2 不复现（openweb 36.8% vs retrieval 40.6%，差 −3.8pp，CI 跨 0）；batch2 的 gold 类别不平衡（supported 73.6%），多数类基线高于所有臂，须配合 balanced accuracy 解读。运行产物与复现命令都在 `batch2/`。

## 第三批（batch3，2026-12-17）

22 条新推文 / 131 条 gold，见 `batch3/README.md` 与 `batch3/results/SUMMARY_batch3.md`。
结论：三臂 verdict 准确率 llm_only 24.4% / retrieval **45.8%** / retrieval_openweb 38.9%（ret−llm +21.4pp 显著、ow−ret −6.9pp 不显著）；盲标 36 条 κ=0.803。三批对照：v0 里 openweb 最好，batch2 与 batch3 里都是 retrieval 最好（差均不显著）——「检索 > 纯 LLM」三批全成立，「开放网络检索最好」未复现。

### batch3 v2（2026-12-18）与三批汇总

tweet 6（aleph-tx）补抓仓库证据后 `claims_batch3_v2.jsonl`（sha `e83e619b…a7be`）取代 v1 成为 batch3 现行 gold：三臂 **llm_only 22.1% / retrieval 42.7% / retrieval_openweb 37.4%**；balanced 0.253 / **0.502** / 0.440（多数类 51.1%）；ret−llm +20.6pp [+12.2,+29.5]、ow−llm +15.3pp [+5.3,+25.8]、ow−ret −5.3pp [−16.0,+5.3]（不显著）。全量盲标（131 条）一致率 80.2%、**κ=0.674（<0.8，未过线）**；26 条分歧详见 `batch3/AGREEMENT_FULL.md`。三批汇总与 Results 草稿见 `notes/2026-12-18-证据链审计三批汇总与batch3v2.md`；batch3 细节见 `batch3/results_v2/SUMMARY_batch3_v2.md`、`batch3/README.md`。

### batch3 v2.1（2026-12-18 09:16）

全量盲标 26 条分歧复核：采纳 17 条、保留 9 条 → `batch3/claims_batch3_v2_1.jsonl`（sha `cf84221c…b4ec`）取代 v2 成为 batch3 现行 gold；预测复用 `runs_v2/`，重评分 **22.9% / 39.7% / 32.1%**（balanced 0.313 / 0.586 / 0.313，多数类 58.0%）；ret−llm +16.8pp [+8.4,+25.4]、ow−llm +9.2pp [+0.0,+19.1]（临界）、ow−ret −7.6pp [−17.6,+3.1]；一致性 κ=0.882（122/131）。见 `batch3/DECISIONS_v2_1.md`、`batch3/results_v2_1/SUMMARY_batch3_v2_1.md`。

## 第四批（batch4，2026-12-18 09:57）：非工具类 22 推文 / 132 条

换一批非工具类推文（新闻/报告/观点）做第四次复现：`batch4/tweets.jsonl`（22 条）→ 证据 `evidence_deep/`（22 文件）→ gold `gold/part_{a,b,c,d}.py`（132 条；sup 74 / qual 26 / unsup 4 / unver 28，多数类 56.1%）→ `claims_batch4.jsonl`（sha `d1824e56…a33b`）。三臂：**llm_only 23.5% / retrieval 47.0% / retrieval_openweb 44.7%**；balanced 0.314 / **0.511** / 0.454（多数类 0.250）；ret−llm **+23.5pp [+13.6,+33.3]**、ow−llm **+21.2pp [+10.6,+31.8]**、ow−ret −2.3pp [−12.1,+7.6]（不显著）。全量盲标 132 条一致率 82.6%、κ=0.697（23 条分歧，未改判）。详见 `batch4/README.md`、`batch4/results/SUMMARY_batch4.md`、`notes/2026-12-18-证据链审计batch4-结果.md`。openweb 引擎混合：parallel 76 + exa 56（parallel 429 后 exa 补齐）。

### batch3 v2.2（2026-12-18 10:25）

9 条保留分歧按第三标注多数票重议（Qwen4-35B-A3B 9/9 + Kimi-K3.1-Pro 7/9）：翻判 6 条、保留 3 条 → `batch3/claims_batch3_v2_2.jsonl`（sha `bda57953…d8fb`）取代 v2.1 成为 batch3 现行 gold；重评分 **22.9% / 42.0% / 32.1%**（balanced 0.314 / 0.611 / 0.313，多数类 57.3%）；ret−llm +19.1pp [+11.4,+27.3]、ow−llm +9.2pp [+0.0,+18.5]、ow−ret −9.9pp [−19.9,+0.0]（后两者临界）；一致性 κ=0.948（127/131，选择性复核）。见 `batch3/DECISIONS_v2_2.md`、`batch3/results_v2_2/SUMMARY_batch3_v2_2.md`。

### batch4 v2（2026-12-18 10:27）

23 条盲标分歧复核：改判 7 条（6 条 qualified→supported、1 条 supported→qualified）、保留 16 条 → `batch4/claims_batch4_v2.jsonl`（sha `d36ab990…1722`）取代 v1 成为 batch4 现行 gold；重评分 **23.5% / 48.5% / 44.7%**（balanced 0.316 / 0.529 / 0.459，多数类 59.8%）；ret−llm +25.0pp [+14.4,+36.4]、ow−llm +21.2pp [+9.8,+32.6]、ow−ret −3.8pp [−15.2,+6.8]；一致性 κ=0.782（116/132，选择性复核）。见 `batch4/DECISIONS_v2.md`、`batch4/results_v2/SUMMARY_batch4_v2.md`。

### 英文投稿骨架与图（2026-12-18 10:35）

`notes/2026-12-18-证据链审计-投稿骨架-EN.md`：Abstract / Introduction / Data & annotation / Experimental setup / Results / Discussion / Limitations / Appendix A（第三标注）/ Appendix B（gold 版本敏感性）/ Appendix C（复现命令），全部数字按现行 gold（v0 v1、b2 v2.1/v3.2、b3 v2.2、b4 v2）从 `metrics.json`/`supplement.json`/`agreement*.json` 对账，`research_numbers` 内部一致性 pass。图：`figures/accuracy_by_gold_version.png`（脚本 `figures/make_accuracy_figure.py`）。旧 Results 草稿（b3 v2.1 / b4 v1 口径）已标注被取代。

### batch4 第三标注 + 英文 LaTeX 初稿（2026-12-18 11:36）

- batch4 剩余 16 条保留分歧的第三标注（Qwen4-35B-A3B）：与 v2 gold 一致 6/16（κ=0.09）、与 B 一致 7/16（κ=0.25）、3 条都不一致；多数票预演 7 条翻判（全部与 B 一致）、9 条保留，未生成 v3。见 `batch4/THIRD_ANNOTATOR_KEPT16.md`。
- 英文初稿（LaTeX）：`audit/paper/main.tex` + `references.bib` → `audit/paper/main.pdf`（11 页，含 Related Work、Appendix A 第三标注、Appendix B 版本敏感性、Appendix C 复现命令；`research_audit` pass、`research_numbers` pass（885 数字 0 findings））。
- Markdown 投稿骨架更新：`notes/2026-12-18-证据链审计-投稿骨架-EN.md`。

### batch4 v3（2026-12-18 11:42）

16 条保留分歧按 {v2 gold, B, Qwen} 三票多数（2/3 才翻；三票各一保留 gold）：翻判 7 条、保留 9 条 → `batch4/claims_batch4_v3.jsonl`（sha `295f589e…05f5`）取代 v2 成为 batch4 现行 gold；重评分 **23.5% / 47.0% / 45.5%**（balanced 0.305 / 0.484 / 0.492，多数类 61.4%）；ret−llm +23.5pp [+12.9,+34.8]、ow−llm +22.0pp [+7.6,+36.4]、ow−ret −1.5pp [−13.6,+9.8]；一致性 κ=0.876（123/132，选择性复核）。见 `batch4/DECISIONS_v3.md`、`batch4/results_v3/SUMMARY_batch4_v3.md`。
- 投稿版（2026-12-18 11:43）：`audit/paper/main.{tex,pdf}` 11 页，摘要 209 词，作者匿名（double-blind），新增 Data and Code Availability / Acknowledgements and Funding 占位、Figure 2（`audit/figures/confusion_evidence_batch4_v3.png`）；`research_audit` pass、`research_numbers` pass（885 numbers, 0 findings）。

### batch3 v2.3（2026-12-18 12:27）

4 条剩余分歧的第四标注（MiniMax-M4，`trae-cn/minimax-m4-max`）：与 v2.2 gold 一致 3/4、与 B 一致 0/4、1 条两者都不一致（B3104）；严格多数下翻判 0 条、保留 4 条 → `batch3/claims_batch3_v2_3.jsonl`（sha `40a02a9d…ee2e`，判定与 v2.2 相同，仅追加 `fourth_annotator_vote`）；κ=0.948 不变，三臂结果不变。见 `batch3/DECISIONS_v2_3.md`。

### 投稿版（NeurIPS 2025 模板，2026-12-18 12:25）

`audit/paper/main.tex` 改用 NeurIPS 2025 模板（`\usepackage{neurips_2025}`，submission 匿名、带行号；`neurips_2025.sty` 已复制到 paper/；旧 article 版留 `main_article_backup.tex` 备份），编译 `main.pdf` 9 页。摘要 209 词；作者匿名（模板自动 anonymous 块）；Acknowledgements/Funding 用模板 `ack` 环境（submission 模式下隐藏），Data and Code Availability 仍为 TODO；Appendix B 新增 per-class precision/recall/F1 表（batch4 v3）和 Figure 2；Appendix A 补 batch4 第三标注与 batch3 第四标注（v2.3）。`research_audit` pass、`research_numbers` pass（970 数字 0 findings）。`kpsewhich lineno.sty` 现可找到（`tlmgr install lineno` 补装）。

### 投稿版（TMLR 模板，2026-12-18 12:44）

- 从历史论文 `/home/liuzewen/gh-fix-20261028/paper/main.tex` 找到作者信息：`Zewen Liu \\ Independent Researcher \\ email`；历史论文同用 TMLR `tmlr.sty` 模板（`tmlr_p12` 等为匿名 TMLR 版）。
- `audit/paper/main.tex` 改为 TMLR：`\usepackage{tmlr}`（默认匿名投稿，页眉 Under review as submission to TMLR；`\author` 填 Zewen Liu 块但默认匿名不显示）；`main_preprint.tex` 为 `[preprint]` 版，标题页显示作者（`main_preprint.pdf` 11 页）。`tmlr.sty`/`tmlr.bst` 从历史论文复制；NeurIPS 版留 `main_neurips_backup.tex`（9 页），article 版留 `main_article_backup.tex`。
- 新增 Reproducibility Statement（gold sha 清单、脚本、bootstrap、单模型单次）；Ethics Statement；Data and Code Availability（写明 artifact 目录 + "available from the corresponding author upon reasonable request; released upon acceptance"）；Acknowledgements and Funding（"no specific funding for this work"）；Use of Generative AI Tools（仿历史论文）。
- `main.pdf` 11 页，摘要 209 词；`research_audit` pass（0 error/0 warning）、`research_numbers` pass（982 数字 0 findings）。Data/Code 公开仓库 URL 尚未建（需用户确认后创建并回填）。

### 公开 artifact 仓库（2026-12-18 13:20）

- 已创建公开仓库 <https://github.com/aidless/evidence-chain-audit>（public，MIT `LICENSE`，README 顶部加「当前状态（2026-12-18 发布快照）」表、目录与必读限制），从本目录推送 2290 个文件（39 MB；排除 `__pycache__` 与 LaTeX 中间产物；`batch3/SHA256SUMS_batch3_v2_3`、`batch4/SHA256SUMS_batch4_v3` 在暂存目录校验通过）。匿名访问仓库页返回 HTTP 200。
- 论文 `paper/main_preprint.tex`（作者可见版）Data and Code Availability 写入公开仓库 URL；匿名投稿版 `paper/main.tex` 改写为 "contained in the artifact package ... released upon acceptance; in the meantime, it is available from the corresponding author upon reasonable request"（不写 GitHub 账号，保持双盲）。
- 重编译 `main.pdf` / `main_preprint.pdf` 各 11 页；`research_audit` pass（main.pdf 0 error / 0 warning，11 页 ≤ 20，PDF 元数据无身份信息）；`research_numbers` pass（1962 numbers, 0 findings，两 tex 合并）。

### 匿名镜像尝试 + main.tex 写 GitHub URL（2026-12-18 13:52）

- 用户选 a b。anonymous.4open.science 托管镜像现要求站内 GitHub 登录（源码 `src/server/routes/repository-private.ts` 的 `POST /` 需要 user；本机 Chrome profile 无 github.com 登录态），**匿名镜像未创建**（无链接可回填）。
- `paper/main.tex`（TMLR 匿名投稿版）Data and Code Availability 与 preprint 改为同一句：公开仓库 URL `https://github.com/aidless/evidence-chain-audit`（按用户选 b，不再保持双盲）。
- 重编译 `main.pdf` 11 页；`research_audit` pass（0 error / 0 warning）、`research_numbers` pass（1962 numbers, 0 findings）；artifact 仓库推送更新。

### 匿名镜像（2026-12-18 15:07，解除 13:52 阻塞）

- 用户登录 GitHub 后，在 anonymous.4open.science 建好托管镜像（查询源码确认创建需站内登录；浏览器会话已就绪后创建）：<https://anonymous.4open.science/r/evidence-chain-audit-9AE4/>（匿名可访问，expires 2027-05-18，after expiry = Remove content；用量 5/5 repos）。
- 镜像源是仓库新增的 `anon` 分支（commit `5bf8fe9`，父提交 main `cdf8fa7`，即 main `bdd727e` 之前的快照）：删除 `paper/main_preprint.*` 与 3 份 backup tex；全局替换 `aidless`→`anon`、`liuzewen`→`anon`、`Zewen*`→匿名；`paper/main.tex` 的 `\author{...}` 改为 `Anonymous Authors`，Data and Code Availability 指向匿名镜像；README 删去 TMLR/发布/登录相关历史并换顶部链接；`LICENSE` 版权人匿名化；commit 作者为 Anonymous/anon@example.com。
- 另在站点表单“Terms to redact”填了 `aidless / liuzewen / Zewen / Liu Zewen / Independent Researcher` 作为纵深防御；预览视图 + 匿名无痕上下文打开镜像验证：README 页 0 命中 `aidless|liuzewen|Zewen`；`paper/main.tex` 页 0 命中身份词与 `github.com`，显示 `Anonymous Authors`；镜像 PDF 与本地 `main.pdf` sha256 完全一致（`c1136ff…`）。
- 论文 `paper/main.tex`（匿名投稿版）Data and Code Availability 从 GitHub URL 改回匿名镜像 URL（恢复双盲），重编译 `main.pdf` 11 页；`research_audit` pass（0 error/0 warning）、`research_numbers` pass（1964 numbers, 0 findings）。preprint 版保持 GitHub URL。
- 仓库 `main` 分支推送 `bdd727e`（paper 主 tex 换镜像 URL + 重建 PDF）与 `anon` 分支 `5bf8fe9`；文档推送 README 后再提交。

### 匿名镜像抽查 + preprint 双链接（2026-12-18 16:50）

- 抽查（无痕匿名上下文，16 项镜像文件）：README、`paper/main.tex/.pdf/.bbl`、`paper/references.bib`、batch2 v2.1/v3.2 REPORT、batch3 v2.2 REPORT + `DECISIONS_v2_3.md` + `claims_batch3_v2_3.jsonl`、batch4 v3 REPORT + `DECISIONS_v3.md` + `README.md` + `claims_batch4_v3.jsonl` + `score.log` + `blind_annotation_prompt_full.md` 全部 HTTP 200，身份词（aidless/liuzewen/zewen/independent researcher/cquag6p4）0 命中；`paper/main.pdf` 与本地 sha256 一致（`c1136ff…aeb`）。`anon` 分支 2284 文件全量 `git grep` 仅 1 处良性命中（检索网页标题 “Independent Researchers”）。记录：`notes/2026-12-18-匿名镜像抽查.md`。
- `paper/main_preprint.tex`（作者可见版）Data and Code Availability 改为 GitHub 仓库 + 匿名镜像两个 URL；重编译 `main_preprint.pdf` 11 页；`research_audit` pass（preprint PDF：0 error / 0 warning，metadata 无身份信息）、`research_numbers` pass（1966 numbers, 0 findings）。已推 repo `main` 分支（`1b92a00`）。

### 镜像刷新 + 全量扫描（2026-12-18 17:10）

- 镜像 README 同步到 main 最新版并匿名化后推 `anon` 分支 `ac5852e`（父 `5bf8fe9`）；anonymous.4open.science dashboard “Force update” 后状态 Ready（commit `ac5852e`，1 分钟前 anonymized）。
- 无痕匿名上下文下载镜像 ZIP（`/api/repo/evidence-chain-audit-9AE4/zip`，14,829,894 字节，sha256 `ea202dbb…abc6a`）：2284 文件 = 2279 文本 + 5 二进制，与 `anon` 分支 `git ls-tree -r` 名单 0 差。全量扫 5 个身份词（大小写不敏感）只命中 1 处：`retrieval_openweb/D04.json` 的外部文章标题 “Independent Researchers …”（良性）；其余 0 命中。
- 刷新后镜像 `README.md` 17317 字符，含新节「匿名镜像抽查 + preprint 双链接（2026-12-18 16:50）」；`paper/main.pdf` sha256 与本地一致（`c1136ff…aeb`）。记录：`notes/2026-12-18-匿名镜像抽查.md`。

### 精简 anon README 为公开版（2026-12-18 19:35）

- 按用户选 a：`anon` 分支 README 重写为面向审稿人的精简公开版（`notes/2026-12-18-匿名镜像公开README.md`：镜像链接 + 论文 + 一句话概述 + 现行结果表 + 必读限制 + 目录 + 复现入口 + License，3060 字节，身份词/`github.com` 0 命中），推送 `anon` `98a03b9`。
- dashboard Force update → 状态 Ready、commit `98a03b9`；无痕上下文复核 README 200（2133 字符，0 命中）；ZIP 14,820,237 字节 sha256 `cd265f50…`，解包 2284 文件（2279 文本 + 5 二进制，34,824,075 字节）；5 词全量仍只命中 1 处良性（`retrieval_openweb/D04.json` 外部文章标题）；ZIP README 与公开源逐字节一致；`main.pdf` sha256 `c1136fff…` 同本地。

## 追加（2026-12-18 19:45）：README 改为双语精简公开版 + main 首页整理（本文件为原 README 长日志）

- `audit/README.md` 现为双语公开版（`notes/2026-12-18-匿名镜像公开README.md`：英文主 + 中文摘要，4778 字节）；本长日志改名为 `audit/HISTORY.md`。
- 仓库 `anon` 分支 `1a4f65e`（README 双语）+ dashboard Force update → Ready；`main` 分支 `0a35b74`（首页 README 同双语版；长日志 `HISTORY.md`）。
- 无痕复核：README 4193 字符、0 身份命中、英文字段与结果表在；ZIP 14,820,969 字节 sha `7811a045…`，2284 文件全量扫描仍只 1 处既有良性命中（`retrieval_openweb/D04.json`）；`main.pdf` sha `c1136fff…` 不变。

## 追加（2026-12-18 20:10）：main README 增 preprint 行 + 投稿前终检冻结

- B：仓库 `main` README 加一行 "**Author-visible preprint:** `paper/main_preprint.pdf` (same paper with the author list; not for anonymous review)."（`d54ed11`）；`anon@1a4f65e` README 不变、无此行。
- C：终检 `paper/main.pdf` 11 页 sha256 `c1136fff…aeb`；`research_audit` pass（0 error / 0 warning），`research_numbers` pass（1966 numbers, 0 findings）；Data availability 指向匿名镜像 URL（PDF 中无 github.com/身份词）；对照 TMLR author guide（双盲匿名、须用 TMLR LaTeX style、无硬页限、补充材料 ≤100 MB 且 PDF/ZIP、匿名）通过；待确认 `tmlr.sty` 版本（2021 来自历史论文）、OpenReview 作者资料、Broader Impact 是否单列。冻结状态见 `notes/2026-12-18-投稿前终检-冻结状态.md`；决策台账已记。

## 追加（2026-12-18 21:10）：官方 TMLR 样式核对 + Broader Impact 节 + 重编 + 镜像刷新

- A：从 `JmlrOrg/tmlr-style-file@main`（2026-12-04 更新）取 `tmlr.sty`/`tmlr.bst` 与本地逐字节比对：**IDENTICAL**（sha256 `816214ff…` / `306fd454…`；仍 2021-01 标注版）。无需替换；样式项由“待确认”改 PASS。
- B：`main.tex` 与 `main_preprint.tex` 在 Ethics 与 Data and Code Availability 之间新增 `\section*{Broader Impact Statement}`（正向：claim 级证据可检视；风险：自动化 verdict 误用/被用于点名个人；缓解：多数类基线、LLM-only 低于多数类、标注者为模型实例、只用公开帖子、MIT+SHA256、输出作审计证据而非自动裁决）。
- 重编：`main.pdf` 11 页 sha256 `0b114320…c1c1`、`main_preprint.pdf` 11 页 sha `01d8ae65…`；`research_audit` pass（0 error / 0 warning）；`research_numbers` pass（1968 numbers, 0 findings）。摘要未改（210 词，空白分词）。
- 仓库：main 推 `ee626af`；anon 推 `4ee2be5`（anon main.tex author=Anonymous Authors、Broader Impact、无 github/身份词），dashboard Force update → Ready `4ee2be5`。
- 无痕复核：README 200 / 4193 字符 / 0 命中；ZIP 14,822,325 B sha256 `79f16431…`；2284 文件全量扫 5 词仍只 1 处良性命中（`retrieval_openweb/D04.json`）；`paper/main.tex` 含 Broader Impact、author Anonymous Authors、镜像 URL、无 github.com；ZIP 内 `main.pdf` sha `0b114320…` = 本地。
