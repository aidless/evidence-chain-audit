# Batch-2 v2（平衡 gold 后复跑）：121 条子主张 / 22 条推文 / 三臂全量重评

- 生成时间：2026-12-17 21:20（Asia/Shanghai）
- 数据：`batch2/claims_batch2_v2.jsonl`（sha256 `496a5be7f3fc56f16c68b01471440635d5b2c741e55c17fc3c6570ff1021905d`，见 `SHA256SUMS_batch2_v2`）
- 变更：v1 的 G001–G106 逐字未动，新增 `gold/part_v2.py` 15 条（G107–G121：13 qualified + 2 unsupported），全部只用 v1 已抓的 `evidence_deep` 页面，无新来源。
- 模型：`opencode-go/deepseek-v4.1-flash`；三臂 121/121 有效（0 parse_fail）。
- 完整表：`results_v2/REPORT.md`、`results_v2/metrics.json`、`results_v2/supplement.json`；预测：`runs_v2/`。

## 新增 15 条（均为对推文措辞的细化/隐含强读法）

| id | 推文 | verdict | 主张要点 | 证据页面（已有） |
|---|---|---|---|---|
| G107 | 1 | qualified | 「40+ Agent 都能装」→ 装上即可用全部能力（扫描磁盘/联网） | khazix README：能力需文件+联网权限，网页聊天框用不了 |
| G108 | 2 | qualified | 「省掉勾轮廓」→ 可直接用于临床、替代医生手工勾画 | TotalSegmentator README：not a medical device / not for clinical use |
| G109 | 3 | qualified | 「喂一张照片就能定位」→ 示例代表未见照片的泛化精度 | geo-sleuth README：两示例是 regression checks，非 unseen 准确率 |
| G110 | 4 | qualified | 「重写一遍」→ 完整重写，可直接替换 0.23 | HF 博客：无训练 API、部分功能未移植、transformers 仍用 0.23、99.99% 输出相同 |
| G111 | 4 | qualified | 「50 倍」→ 预处理从瓶颈变成几乎感觉不到存在 | HF 博客：single-thread up-to 50×；tokenizer 历史上通常不是瓶颈 |
| G112 | 5 | qualified | 「配上 Skill 就能做 PCB 设计检查」→ 无需别的东西 | README Requirements：KiCad + KiCad MCP server + Node.js 18+ + PyMuPDF/numpy |
| G113 | 6 | qualified | 「录像和练习免费」→ 完整课程体验（助教/学分）也免费 | cs193t：auditor 不能到场、无助教支持，学分要走 Stanford Online 交学费 |
| G114 | 8 | qualified | 「1 epoch vs 10 epoch」→ 训练效率高 10 倍（同条件） | 项目页：Published LeWM 自己 10-epoch CEM 协议、非 paired control |
| G115 | 11 | qualified | 「AI 拍照认食物/聊天记饮食」→ 开箱即用 | FAQ：需在 UI 配置自己的 LLM provider 凭据 |
| G116 | 12 | qualified | 「开源 Harness」→ 端到端全自动出图（无需人选风格/目检） | README：先给 6 张预览等用户选；审核工具不能看图、不能代替人工目检 |
| G117 | 16 | qualified | 「现已开源」→ 公开版等同正式出版版、无需购买 | 仓库是 book draft（2024-12）；Springer 版 © 2025 需购买、无 license |
| G118 | 17 | qualified | 「只帮几个容易翻车的环节」→ 不覆盖完整流程 | README skills 覆盖 triage/implement/implement-spec/wayfinder/tdd/code-review 等整条流程 |
| G119 | 22 | qualified | 「全丢给它自己去扫」→ 全流程无人介入（登录也自动化） | README：X/LINUX DO 要本人扫码/输验证码；全程只读、不下单不领券 |
| G120 | 19 | unsupported | 「工具调用提升 11 分」 | 厂商表：BFCL v3 +5.0、v4 +4.2、τ² +1.8；+11.4 只属 τ³ 任务完成 |
| G121 | 14 | unsupported | （为何「手写 harness 到头」）有同行评议论文的实验支持 | 事实核查 Hype/无此论文；被引 2609.35738 是 harness learning，非该论断 |

## 结果对比（v1 → v2）

| 指标 | v1 (n=106) | v2 (n=121) |
|---|---|---|
| gold supported 占比 | 78/106 = 73.6% | 78/121 = 64.5% |
| 多数类基线（恒 supported）准确率 | 73.6% | 64.5% |
| 四类分布 | sup 78 / qual 9 / unsup 2 / unver 17 | sup 78 / qual 22 / unsup 4 / unver 17 |
| 有 condition 的 claim 数（匹配项） | 11 | 26 |

verdict 准确率（4 类，按推文聚类 bootstrap 95% CI）：

| 臂 | v1 | v2 |
|---|---|---|
| llm_only | 24.5% [16.4, 32.7] | 22.3% [14.9, 29.7] |
| retrieval（冻结语料 BM25） | 40.6% [32.4, 50.0] | 39.7% [32.1, 47.9] |
| retrieval_openweb | 36.8% [27.7, 45.6] | 36.4% [28.4, 44.2] |

v2 配对差：retrieval−llm_only **+17.4pp [+9.2, +25.2]**；openweb−llm_only **+14.0pp [+5.2, +23.1]**；openweb−retrieval **−3.3pp [−13.1, +7.0]**（不显著）。

balanced accuracy（4 类 recall 均值，`results_v2/supplement.json`）：llm_only 0.295（supported 0.103 / qualified 0.136 / unsupported 0 / unverifiable 0.941）；retrieval 0.511（0.359 / 0.227 / 0.75 / 0.706）；openweb 0.323（0.385 / 0.364 / 0.25 / 0.294）；多数类 0.250。→ 平衡化后 **retrieval 仍领先，openweb 与多数类基线接近**（openweb 几乎不判 unverifiable、risk-averse 判 qualified/supported，被两批共同的「unsupported 召回 0」拖低：v1 openweb unsupported 召回 0、v2 0.25）。

证据链（v2）：至少一条有效证据的 claim 比例 llm_only 5.8% / retrieval 82.6% / openweb 95.9%；URL 命中 gold 证据 2.6% / 64.7% / 29.3%；证据链接有效率 88.9% / 96.9% / 96.1%。

## 结论

1. 平衡 15 条后**排序不变**：retrieval（39.7%）> openweb（36.4%）> llm_only（22.3%），且两检索臂对纯 LLM 的正差仍显著（+17.4pp、+14.0pp），openweb∓retrieval 仍不显著 → v0 的「openweb 最好」不复现这一结论是稳的，不是 gold 不平衡造成的。
2. 多数类基线从 73.6% 降到 64.5%，仍高于所有臂的 4 类准确率；balanced accuracy 下三臂仍都高于多数类（0.250），retrieval 0.511 最高。
3. **条件召回不能跨版本比较**：v2 条件匹配是关键词子串（score.py 旧口径），新增条件词表里含通用词（「权限」「配置」「登录」「临床」「未说明…」等），llm_only 在无来源时靠泛化猜测就命中了不少；v2 的 condition_recall 数字（61.5%/73.1%/65.4%）整体上移，「retrieval−llm_only 条件召回」由 v1 的 +45.5pp 变为 +11.5pp（CI [−8.0, +28.6]，不显著）。这是**测量口径的伪影**，不是模型变强/变弱。结论只认 verdict 准确率与 balanced accuracy。
4. 15 条新增中有 13 qualified / 2 unsupported 是按 v1 判据从同一批 evidence_deep 推出的「隐含强读法」：matching 关键词、gold_note、condition 文本见 `gold/part_v2.py`；其中 G116（全自动 Harness）、G118（只帮几个环节）、G121（论断有论文证据）属于对推文的解释性细化，若第二标注者不认，可单列敏感性分析。

## 运行改动与限制（v2 特有）

- 语料池随 v2 证据 URL 从 36 扩到 39 篇；BM25 对 v1 的 106 条中 **18 条**（`retrieval_changed_ids.json`）的 top-3 变了，这 18 条连同新增 15 条一起重跑了 retrieval 臂预测（runs_v2/retrieval 由 88 条旧 + 33 条新组成）。
- llm_only 臂只重跑了 15 条新 claim（旧 106 条预测逐字复用，因为 prompt 只含 claim 文本）。
- openweb 检索：旧 106 条复用 v1 结果；新增 15 条走同一条 `retrieve_openweb.py --engine parallel`（0 error、0 空结果），引擎分布变为 parallel 111 / keenable 7 / tavily 3。
- v2 runs 的旧 106 条 openweb 臂预测 = v1 逐字复用（检索输入未变）。
- `score.py` 的 REPORT 仍写 v0 标题与「Exa + web_fetch」旧标签（未改冻结脚本）；实际引擎见上。
- 单人单遍 gold（含 v2 新增），无第二标注者一致性；时点性主张按 2026-12-17 抓取记。

## 复现

```bash
cd notes/xlinks-20261217/audit
python3 batch2/build_corpus_b2_v2.py && python3 batch2/retrieve_b2_v2.py
# 三臂预测见 README「v2 平衡 gold 版」小节；runs_v2 已落盘
python3 score.py --claims batch2/claims_batch2_v2.jsonl --results-dir batch2/results_v2 --runs-dir batch2/runs_v2
python3 batch2/supplement.py --claims claims_batch2_v2.jsonl --runs-dir runs_v2 --out results_v2/supplement.json
```
