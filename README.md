# Evidence-Chain Audit of AI Research Claims

**Anonymous artifact (double-blind review):** <https://anonymous.4open.science/r/evidence-chain-audit-9AE4/> · **Paper:** *Retrieval Augments, but Does Not Replace, Verification: A Four-Batch Audit of Evidence Chains for Social-Media Research Claims* (TMLR anonymous submission; `paper/main.pdf`).

**Author-visible preprint:** `paper/main_preprint.pdf` (same paper with the author list; not for anonymous review).

This repository is the complete reproducible artifact for the paper: claim-level gold labels (`claims*.jsonl`), evidence snapshots (`batch*/evidence*`, `retrieval*/`), three-arm baseline runs and predictions (`runs*/`, `batch*/runs*/`), scoring and agreement scripts, result tables (`results*/`, `batch*/results*/`), and the paper's LaTeX source and PDF (`paper/`).

## Current results (2026-12-18 snapshot)

Verdict accuracy of the three arms (order: LLM only / frozen-corpus retrieval / open-web retrieval); the last column is balanced accuracy (macro recall over the 4 classes):

| gold version | n | majority baseline | accuracy (llm / retrieval / openweb) | balanced accuracy (llm / retrieval / openweb) |
|---|---|---|---|---|
| v0 v1 | 141 | 35.5% (50/141) | 19.1 / 28.4 / 41.8 | 0.301 / 0.381 / 0.405 |
| batch2 v2.1 | 121 | 64.5% (78/121) | 24.8 / 45.5 / 36.4 | 0.380 / 0.564 / 0.342 |
| batch2 v3.2 | 126 | 61.9% (78/126) | 24.6 / 44.4 / 37.3 | 0.376 / 0.527 / 0.363 |
| batch3 v2.2 = v2.3 | 131 | 57.3% (75/131) | 22.9 / 42.0 / 32.1 | 0.314 / 0.611 / 0.313 |
| batch4 v3 | 132 | 61.4% (81/132) | 23.5 / 47.0 / 45.5 | 0.305 / 0.484 / 0.492 |

Key limitations (must-read): gold labels were drafted by four subagents and are not human-expert annotations; the second/third/fourth annotators are also model instances; results come from a single model with a single run per arm, so no variance across seeds is estimated; the majority-class baseline exceeds the three arms' raw accuracy under most settings, so compare balanced accuracy across batches; the frozen-retrieval corpus is the gold evidence pool itself (oracle-ish) and cannot be read as retrieval ability; condition recall uses keyword matching; the open-web arm mixes search engines; numbers are as of 2026-12-17/18 for posts dated 2026-12-16/17. See each batch's `README.md` and `results_*/SUMMARY*.md` for details.

## Repository layout (top level)

`claims*.jsonl` (gold claims) · `gold/` · `corpus.jsonl` (v0 frozen corpus) · `retrieval/`, `retrieval_openweb/` (retrieved evidence) · `runs/` (three-arm predictions) · `results*/` · `batch2/`, `batch3/`, `batch4/` (three later replication batches, each with claims, evidence, decisions, results and SHA-256 manifests) · `figures/` · `paper/` (TMLR anonymized submission LaTeX source and PDF) · `score.py`, `run_baselines.py`, `retrieve*.py`, `validate.py`.

## Reproduction

- Per-batch commands: see `batch*/README.md`, each `results_*/SUMMARY*.md`, and Appendix C of the paper.
- Top-level entry scripts: `validate.py` (gold integrity), `build_corpus.py` + `retrieve.py` (v0 frozen retrieval), `retrieve_openweb.py` (open-web retrieval), `run_baselines.py` (three arms), `score.py` (main table and paired bootstrap CIs). Each gold version ships with SHA-256 manifests (e.g. `batch3/SHA256SUMS_batch3_v2_3`, `batch4/SHA256SUMS_batch4_v3`).

## License

MIT (see `LICENSE`). Evidence snapshots quote public X/Twitter posts and are retained solely to verify audit judgments.

---

## 中文摘要

**匿名镜像：** <https://anonymous.4open.science/r/evidence-chain-audit-9AE4/> · **论文：** *Retrieval Augments, but Does Not Replace, Verification: A Four-Batch Audit of Evidence Chains for Social-Media Research Claims*（TMLR 匿名投稿版 `paper/main.pdf`）。

本仓库是论文的完整可复现 artifact：主张级 gold 数据（`claims*.jsonl`）、证据快照（`batch*/evidence*`、`retrieval*/`）、三臂基线运行与预测（`runs*/`、`batch*/runs*/`）、打分与一致性脚本、结果表（`results*/`、`batch*/results*/`）以及论文 LaTeX 源与 PDF（`paper/`）。

现行结果（2026-12-18 快照）见上表（顺序：纯 LLM / 冻结语料检索 / 开放网络检索；末列为 balanced accuracy）。必读限制：gold 由 4 个子代理起草、非人类专家标注，第二/第三/第四标注者都是模型实例；单模型单次运行无方差估计；多数类基线高于多数设定下的三臂 raw accuracy；冻结检索的语料就是 gold 证据池（oracle-ish），不能当检索能力；condition recall 为关键词口径；开放网络检索引擎为混合引擎；时点数字为 2026-12-17/18，来源推文为 2026-12-16/17。详见各 batch 的 `README.md`、`results_*/SUMMARY*.md` 与论文附录 C（复现命令）。证据快照转引自公开 X/Twitter 帖子，仅用于复核审计判定；许可 MIT（见 `LICENSE`）。
