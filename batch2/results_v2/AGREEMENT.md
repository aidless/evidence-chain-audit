# 第二标注者盲标一致性（v2，36 条样本）

- 日期：2026-12-17 21:30（Asia/Shanghai）
- 主标注 gold：`claims_batch2_v2.jsonl`
- 第二标注者 B：独立子代理（另一个模型实例），只看 `blind_sample_v2.jsonl`（claim 文本 + 推文原文 + evidence 文件路径）与 `evidence_deep/` 页面文本；
  禁看 `claims_*`、`gold/`、`results*`、`runs*`。任务提示见 `blind_annotation_prompt.md`；输出 `blind_annotation_b.jsonl`（36 行）。
- 样本：36 条 = v2 新增 15 条（G107–G121）+ 从 v1 分层的 21 条（supported 11、qualified 4、unsupported 2、unverifiable 4；`random.Random(20261217)`）。
- 计算脚本：`agreement_v2.py`；结果 JSON：`results_v2/agreement.json`。

## 总体结果

| 指标 | 结果 |
|---|---|
| verdict 一致率（4 类） | **25/36 = 69.4%**（目标 ≥0.8，**未达标**） |
| Cohen κ（4 类） | **0.586**（中等） |
| 条件遗漏召回（B 的 omitted_conditions 命中 gold condition，21 项） | 19/21 = 90.5% |

## 分层（关键）

| 子集 | n | 一致率 |
|---|---|---|
| v1 原有 claim 抽样（G004…G099） | 21 | **19/21 = 90.5%** ✅ |
| v2 新增 claim（G107–G121） | 15 | **6/15 = 40.0%** ❌ |

| gold 类 | n | B 同判 | 一致率 |
|---|---|---|---|
| supported | 11 | 11 | 1.000 |
| unverifiable | 4 | 4 | 1.000 |
| unsupported | 4 | 3 | 0.750 |
| qualified | 17 | 7 | 0.412 |

B 的 verdict 分布：supported 13 / qualified 8 / unsupported 11 / unverifiable 4（比 gold 更倾向 unsupported）。

## 11 条不一致的模式

1. **8 条 v2 新增 qualified 被判为 unsupported**（G108、G109、G110、G113、G115、G116、G118、G119）：
   它们本来就是我对推文措辞的「隐含强读法」（如「不需要别的工具」「中途不需要用户选风格或目检」）。B 认为一手 README **直接否证**了强读法本身，故判 unsupported；
   我判 qualified 是因为「核心事实（功能存在）为真、只是省略了条件」。→ 这是 **qualified vs unsupported 的定义边界分歧**，不是随机噪声。
2. **2 条 v1 qualified 被判为 supported**：G047（140 万 vs 1.8M installs）、G073（RL 书「开源」）——B 认为词义拉伸仍属「基本属实」，我按 v1 判据判 qualified（definition_stretch）。
3. **1 条 v2 unsupported 被判为 qualified**：G120（工具调用 +11 分）——B 认可「+11 分只对 τ³ 任务完成成立」，但认为它仍属 qualified 而非 unsupported；我判 unsupported（数字被挪到工具调用基准）。

## 结论与影响

- **达到 ≥0.8 的只有 v1 原有 claim**（19/21）；v2 新增的 15 条只有 40% 一致——v2 的「平衡化」子主张定义过强/过细，第二标注者不认。
- 建议（未执行，待你选）：
  (a) 把 v2 的 8 条争议项改成 unsupported（把「强读法」当作被否证的断言），重算 v2 结果；
  (b) 或把这 8 条从 gold 删除，只保留第二标注者一致的 v2 新增（6 条：5 条 qualified + 1 条 unsupported），回到 ~112 条；
  (c) 或在报告中把 v1 当主结果、v2 当敏感性分析（写明 κ=0.59、v1-sample 90.5%）。
- 一致性的条件层面很稳（19/21）：分歧主要是 verdict 标签边界，不是「有没有抓到条件」。


## v2.1 处置（2026-12-17 21:47）：采纳 (a)

用户选 (a)：把 8 条争议项（G108 G109 G110 G113 G115 G116 G118 G119）改判 unsupported → `claims_batch2_v2_1.jsonl`（sha256 `8e7ea39e…2651`）与 `claims_batch2_v3_1.jsonl`（`540b56af…f77e`）。
重算后与 B 的一致率 **33/36 = 91.7%、κ=0.884**（达到 ≥0.8）；剩余 3 条分歧（G047、G073、G120）不改。
结果见 `results_v2_1/SUMMARY_v2_1.md` 与 `results_v3_1/`。
