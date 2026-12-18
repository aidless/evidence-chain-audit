# Batch-2 结果：第二批 22 推文 / 106 gold 子主张

- 生成时间：2026-12-17（Asia/Shanghai）
- 数据：`batch2/claims_batch2.jsonl`（sha256 `5824623d20f122b7879801cf7cfa5bf7ca7d3e91247f7622afa801669b1252c4`，见 `SHA256SUMS_batch2`）
- 模型：`opencode-go/deepseek-v4.1-flash`，三臂相同；local gateway
- 三臂：`llm_only` / `retrieval`（冻结 gold-URL 语料库 BM25，36 docs）/ `retrieval_openweb`（开放网络检索）
- 完整表见 `results/REPORT.md`、`results/metrics.json`；不平衡补充见 `results/supplement.json`

## 主结果（verdict 四类准确率）

| 臂 | v0（34 推文 / 141 条） | batch2（22 推文 / 106 条） |
|---|---|---|
| llm_only | 18.4% | 24.5% [16.4, 32.7] |
| retrieval（BM25，gold-URL 语料） | 28.4% | 40.6% [32.4, 50.0] |
| retrieval_openweb | 40.4% | 36.8% [27.7, 45.6] |
| 多数类基线（恒判 supported） | — | **73.6%** |

配对差（batch2，按推文聚类 bootstrap，95% CI）：
- retrieval − llm_only：**+16.0pp [+9.1, +23.6]**（显著）
- retrieval_openweb − llm_only：**+12.3pp [+0.9, +23.4]**（勉强）
- retrieval_openweb − retrieval：**−3.8pp [−16.0, +8.9]**（不显著）

## 结论

1. **v0 的「开放网络检索最好」在 batch2 上不复现**：batch2 里 `retrieval`（冻结语料）40.6% > `retrieval_openweb` 36.8%，差 −3.8pp 且 CI 跨 0；v0 中 openweb 比 retrieval 高 +11.9pp（CI [+2.0, +21.8]）。两个检索臂相对 llm_only 都为正，但两臂之间的排序不稳定。
2. **注意 gold 严重不平衡**：batch2 gold 中 supported 78/106（73.6%），所以任何臂的 4 类准确率都**低于「恒答 supported」基线**。不平衡指标（`supplement.py`）：balanced accuracy retrieval 0.593 > llm_only 0.317 > openweb 0.281 > majority 0.250；openweb 在 2 条 unsupported 上召回 0、在 unverifiable 上召回 0.294（大量判成 qualified/supported）。这一批的「overreject_supported」占 llm_only 70/106、retrieval 52/106、openweb 48/106。
3. **条件召回在 batch2 上也只有 11 个 gold condition（9 条 qualified）**，n 太小：retrieval 63.6%（7/11）vs openweb 45.5%（5/11）vs llm_only 18.2%（2/11），配对 CI 极宽，只能作方向参考。
4. **证据链质量**（相对稳定）：至少给一条有效证据的 claim 比例 llm_only 6.6% → retrieval 85.8% → openweb 95.3%；URL 命中 gold 证据：retrieval 66.3% vs openweb 29.7%（与 v0 的 50.8% vs 15.6% 同向——冻结语料臂的 URL 命中天然更高，因为语料池就是 gold URL 池，属口径优势不是能力）。
5. batch2 特有的标注偏差：先看证据再写主张，supported 78/106（73.6%）；v0 的 gold 分布是 supported 47 / qualified 52 / unsupported 25 / unverifiable 17（141 条，supported 仅 33.3%，且 qualified 52 条 → 条件总数 94）。两批 gold 类别分布完全不同（v0 以 qualified 为主、batch2 以 supported 为主），所以 **跨批比较只能比「排序/增量」，不能直接比百分比数值**。

## 已知限制

- 单人单遍 gold，无第二标注者 / 一致性系数（v0 同）。
- `retrieval_openweb` 检索引擎是混合的：parallel 96、keenable 7、tavily 3（parallel 免费额度 429 后改用 keenable 补齐）；v0 也是混合（parallel 103、exa 36、anysearch 2）。`REPORT.md` 里把 openweb 臂标成「Exa + web_fetch」是 v0 score.py 的旧标签，实际不是 Exa。
- openweb 臂 LLM 推理时有 14/106 次 120s 超时（parsed fail），已删掉这 14 行用 workers=1 重跑补齐，最终 106/106 有效、0 parse_fail；重跑日志 `run_openweb_arm_retry.log`。
- 推文文本来自 xhome 抓取，部分长推文被截断；截断断句判 unverifiable。
- 时点性数字（Star、榜单）按 2026-12-17 抓取记，榜单类没取到 → unverifiable。
- 条件召回在 batch2 上分母仅 11，CI 宽，不构成强证据。

## 复现

见 `README.md` 的「复现命令」；结果文件：
`batch2/results/{REPORT.md,metrics.json,supplement.json,url_cache.json}`；
run 文件 `batch2/runs/{llm_only,retrieval,retrieval_openweb}.predictions.jsonl`。
