# AI 研究主张证据链审计 · 匿名 artifact

**匿名镜像：** <https://anonymous.4open.science/r/evidence-chain-audit-9AE4/> · **论文：** *Retrieval Augments, but Does Not Replace, Verification: A Four-Batch Audit of Evidence Chains for Social-Media Research Claims*（双盲投稿版 `paper/main.pdf`）。

本仓库是论文的完整可复现 artifact：包含主张级 gold 数据（`claims*.jsonl`）、证据快照（`batch*/evidence*`、`retrieval*/`）、三臂基线运行与预测（`runs*/`、`batch*/runs*/`）、打分与一致性脚本、结果表（`results*/`、`batch*/results*/`）以及论文 LaTeX 源与 PDF（`paper/`）。

## 现行结果（2026-12-18 快照）

三臂 verdict 准确率（顺序：纯 LLM / 冻结语料检索 / 开放网络检索）；最后一列为 balanced accuracy（4 类宏平均召回）：

| gold 版本 | n | 多数类基线 | 三臂准确率（llm / retrieval / openweb） | balanced accuracy（llm / retrieval / openweb） |
|---|---|---|---|---|
| v0 v1 | 141 | 35.5% (50/141) | 19.1 / 28.4 / 41.8 | 0.301 / 0.381 / 0.405 |
| batch2 v2.1 | 121 | 64.5% (78/121) | 24.8 / 45.5 / 36.4 | 0.380 / 0.564 / 0.342 |
| batch2 v3.2 | 126 | 61.9% (78/126) | 24.6 / 44.4 / 37.3 | 0.376 / 0.527 / 0.363 |
| batch3 v2.2 = v2.3 | 131 | 57.3% (75/131) | 22.9 / 42.0 / 32.1 | 0.314 / 0.611 / 0.313 |
| batch4 v3 | 132 | 61.4% (81/132) | 23.5 / 47.0 / 45.5 | 0.305 / 0.484 / 0.492 |

必读限制：gold 由 4 个子代理起草、非人类专家标注，第二/第三/第四标注者都是模型实例；单模型单次运行无方差估计；多数类基线高于多数设定下的三臂 raw accuracy，跨批比较请看 balanced accuracy；冻结检索的语料就是 gold 证据池（oracle-ish），不能当检索能力；condition recall 为关键词口径；开放网络检索引擎为混合引擎；时点数字为 2026-12-17/18，来源推文为 2026-12-16/17。详见各 batch 的 `README.md` 与 `results_*/SUMMARY*.md`。

## 目录（顶层）

`claims*.jsonl`（gold 主张）· `gold/` · `corpus.jsonl`（v0 冻结语料）· `retrieval/`、`retrieval_openweb/`（检索证据）· `runs/`（三臂预测）· `results*/` · `batch2/`、`batch3/`、`batch4/`（后续三批复现集，各自带 claims、证据、decisions、results 与 SHA256 清单）· `figures/` · `paper/`（TMLR 匿名投稿版 LaTeX 源与 PDF）· `score.py`、`run_baselines.py`、`retrieve*.py`、`validate.py`。

## 复现

- 各 batch 的命令见 `batch*/README.md`、各 `results_*/SUMMARY*.md` 与论文附录 C（复现命令）。
- 根目录入口脚本：`validate.py`（gold 完整性）、`build_corpus.py` + `retrieve.py`（v0 冻结检索）、`retrieve_openweb.py`（开放网络检索）、`run_baselines.py`（三臂）、`score.py`（主表与配对 bootstrap CI）。gold 各版本带 SHA-256 清单（如 `batch3/SHA256SUMS_batch3_v2_3`、`batch4/SHA256SUMS_batch4_v3`）。

## License

MIT（见 `LICENSE`）。证据快照转引自公开 X/Twitter 帖子，仅用于复核审计判定。
