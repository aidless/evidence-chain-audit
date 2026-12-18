# 标注规范（SCHEMA v0）

数据集：`claims.jsonl`，一行一条子主张（gold），来源是 `notes/xlinks-20261217/` 34 条推文的深研报告
（`deep/A..F*.md` + `深研总报告.md`）。**不新增未核实来源**：每条 evidence 只引用深研时已抓取/核对的 URL；
找不到一手来源的标 `evidence: []` 并判 `unverifiable`。

## 1. 字段

| 字段 | 含义 |
|---|---|
| `id` | 唯一 ID（A/B/C/D/E/F 为主题前缀） |
| `tweet_no` | 总报告表格行号 1–34 |
| `theme` | JEPA / 具身 / 安全 / 科学金融 / 副业变现 / 资源职业 |
| `author`, `tweet_id` | 推文作者与 id（tweet URL = `https://x.com/{author}/status/{tweet_id}`） |
| `claim` | 被审计的子主张（取自推文原句，改写成独立可判的陈述） |
| `claim_type` | numeric / entity / attribution / causal / date / quote / capability / definition / comparison / absolute / policy / general / claim |
| `verdict` | gold 判定，见下 |
| `amplification` | 放大类型，可多选，见下 |
| `conditions` | 主张省略/掩盖的关键条件；每条含 `text`（人读）与 `match`（评分时的关键词组，任一命中即算召回） |
| `evidence` | 一手/官方/二手来源 URL + `note`（深研中核过的具体事实） |
| `gold_note` | 判定理由与关键数字 |
| `src` | 深研报告位置 |

## 2. verdict 四类判据

- `supported`（属实）：按原样成立，一手来源支持，且没有会改变结论的关键遗漏。
- `qualified`（属实但需限定）：核心事实为真，但遗漏了重要条件 / 口径 / 协议 / 时间 / 范围，按原样读会误导。
  → `conditions` 必须非空，`amplification` 至少含一个放大类型。
- `unsupported`（不实 / 夸大）：关键事实错误，或结论超出其自身证据（原文没有的因果、绝对化、张冠李戴）。
  → `conditions` 写明被省略或改写的关键事实。
- `unverifiable`（无法证实）：没有一手来源、查无实据、匿名截图、仅观点/推演。
  → 允许 `evidence: []`。

判定顺序：①数字/引语是否能在一手来源逐字对上（不能→unsupported 或 unverifiable）；
②对上后，按原样读会不会误导（会→qualified，并填 conditions）；③没有一手来源→unverifiable。
**「数字真实」不等于「结论成立」**——只看原推文放大了哪一层。

## 3. amplification 放大类型（11 类）

| code | 中文 | 判据 |
|---|---|---|
| `condition_omission` | 条件省略 | 关键阈值/协议/前提/开关被省 |
| `protocol_mismatch` | 跨协议对比 | 不同基准/协议/模型代际直接对比 |
| `attribution_mismatch` | 主体错配 | 模型/项目/人物/来源张冠李戴或误引 |
| `temporal_misrepresentation` | 时间错位 | 旧闻当「刚刚」/时间线被压缩 |
| `absolute_overclaim` | 绝对化升维 | 由局部结果推出「终结/取代/碾压/每次」 |
| `base_rate_neglect` | 基数忽略 | 相对倍数掩盖绝对值很小 |
| `evidence_substitution` | 证据替代 | 自评/自述/二手/截图/AI 生成当一手证据 |
| `definition_stretch` | 定义拉伸 | 「开源」「破解」「技能数」「顶刊」等词义被拉伸 |
| `feasibility_omission` | 门槛省略 | 成本/合规/平台规则/版号/主体被省 |
| `anecdote_generalization` | 个案推一般 | 单一自述当普遍规律（幸存者偏差） |
| `unsourced` | 无出处 | 查无实据/匿名转述/仅观点 |

## 4. 边界（可/不可标注）

- 可标注：推文正文或配图中**可独立复核**的陈述（数字、引语、归属、因果、时间、政策、能力断言）。
- 不可标注：纯情绪、纯建议、反问、祈使句（「明天炒…」这类只有作为可核查的预测/主张时才收）。
- 一条推文拆成多个子主张，一条子主张只判一件事；因果与数字分开（如「数字对」与「打平 7B」是两条）。
- 反讽/口语（「碾压」「干懵」）按可检验的比较主张处理：给出对照对象与口径。
- 不把一个 claim 的放大类型贴到另一条 claim 上。
- 新增来源必须先过「一手来源」标准（arXiv abs / GitHub / 官方博客 / 公司公告 / 官方文档 / 正规媒体），
  且能被当前 `evidence` 中已有来源替代或补足；v0 **不新增任何来源**。

## 5. 一致性口径（v0 已知缺口）

- 本版 gold 为**单人单遍**标注（从已有深研报告抽取），未做两人/两法一致性检验；
  因此它是 v0 开发集，不宣称达到 B 方案的 ≥0.8 一致性。
- 冻结：`sha256sum -c SHA256SUMS` 校验 `claims.jsonl`；任何修改都视为新版本。

## 6. v1 复核修订（2026-12-17，30 条分歧样本复核后）

### 6.1 实质性门槛（materiality gate）——判 qualified 前必须过三问

1. 省略该条件，会不会改变「主张是否成立」的判断？ 2. 不写它，读者会不会得出错误结论？
3. 它是不是主张成立的必要前提/协议条件？
**三问全否 → 判 supported**（限制写进 `gold_note`，不进 `conditions`，`amplification` 置空）。

### 6.2 三类不是「被省略的条件」

- **核实者的未知 ≠ 被省略条件**：如「查不到语料截止日期/无法排除时间泄露」——未知不改变主张真值，判 supported + gold_note 记风险。
- **方法细节 ≠ 遗漏**：如「V-JEPA 2-AC 的 predictor 带动作条件、<62h 机器人视频后训练」是定义/复现细节，不使主张误导，判 supported。
- **时点性主张**（「至今/目前」）：`gold_note` 必须写检查日期（本次例：A01 至 2026-12-16）。

### 6.3 边界规则

- 观点/预测类（无一手数据）→ `unverifiable`，不判 `unsupported`（例：F16、B11）。
- 无出处断言 → `unverifiable`；只有事实错误/结论超出证据 → `unsupported`（例：F36、F24）。
- 建议/教程类（「怎么做」）默认不纳入可判主张；确需入库判 `unverifiable`（例：E07）。
- 定义性陈述（「X 就是这么用」）判 `supported`；同一主题的夸张转述单独成 claim 判 `qualified`（例：A22 vs A28）。

### 6.4 v0 → v1 修订记录

- D09（Kronos 零样本）、A23（V-JEPA 2-AC）：`qualified → supported`（理由见 `results/review30.md` 与 v1 的 `revised_from` 字段）。
- v0 冻结文件 `claims.jsonl` 不改（sha256 `22f0054c…`）；v1 为 `claims_v1.jsonl`（sha256 `e343dd3a…`），
  `SHA256SUMS_v1` 校验；`results_v1/` 为对应的三臂结果。
- 宽松率：qualified 抽样 15 条中 2 条（13.3%）被改判；样本小，仅作警示。
