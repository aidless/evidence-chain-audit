# 30 条分歧样本 · 错误归因复核（C）

- 生成：2026-12-17；样本：`results/review30.selected.jsonl`（seed 20261217，确定性抽样）
- 决定：`results/review30.decisions.jsonl`；判读：本对话（作者）
- 抽样规则：S1 gold=qualified 15 条（先取三臂中任一臂判 supported/unsupported 的边界样本，再补随机）；
  S2 gold=supported 8 条（三臂任一判 qualified/unsupported/unverifiable）；S3 gold=unsupported/unverifiable 7 条（任一臂判错）。

## 结论

1. **qualified 判据确有宽松泛化**：30 条里 2 条 gold=qualified 站不住（D09、A23），都是把「核实者的未知」或「方法细节」当成了「主张省略的条件」。
   已改判 supported → `claims_v1.jsonl`（sha256 `e343dd3a…`），v0 原样保留、冻结不改。15 条 qualified 抽样中宽松率 2/15=13.3%（CI 宽，仅作提示）。
2. **模型侧的主错误不是乱判，是判不动/判错**：30 条里 18 条归因为「gold 正确、模型判错」；三臂在这 30 条（按分歧选出，不代表总体准确率）上判对：llm_only 6/30、retrieval 10/30、openweb 5/30。
3. **gold=supported 被模型降级 3 条**（C09、F04、A22）：模型把「方法细节/常用做法」当条件遗漏，属过度加码，gold 不改。
4. **7 条是判据边界**（观点/预测类、建议类、无出处 vs 事实错误、时点性主张）：gold 判断维持，但规则要在手册写明（见下）。

## 逐条

| # | id | gold | llm | ret | openweb | root cause | 决定 | 复核说明 |
|---|---|---|---|---|---|---|---|---|
| 1 | D10 | qualified | unverifiable | unverifiable | supported | gold_ok_model_missed | keep | gold qualified 对：+93% 是相对小基数的提升，绝对 RankIC 仅 0.0254 会改变读者判断；openweb 判 supported 漏掉基数。 |
| 2 | E21 | qualified | unverifiable | unsupported | qualified | gold_ok_model_missed | keep | gold qualified 对：仅支持有源码的开源 App，跑不了闭源 App；openweb 答对 qualified，retrieval 误判 unsupported。 |
| 3 | E02 | qualified | unverifiable | unsupported | qualified | gold_ok_model_missed | keep | gold qualified 对：数字全是本人采访自述、无第三方核验；openweb 答对。 |
| 4 | C18 | qualified | unverifiable | unverifiable | unsupported | gold_ok_model_missed | keep | gold qualified 对：「破解」是渐近理论突破（256 位 ECC 2^151 vs Pollard 2^128），当事人明说现实无威胁；openweb 判 unsupported 过重。 |
| 5 | A04 | qualified | unverifiable | unverifiable | unsupported | gold_ok_model_missed | keep | gold qualified 对：4.39× 是 3 条 prompt 在线演示，离线 160 次准确率 37.5% 被省；openweb 判 unsupported 过重。 |
| 6 | E20 | qualified | unverifiable | unsupported | unverifiable | rubric_boundary | keep | 趋势判断型主张：证据只有单一自述与媒体侧证，qualified 可接受但 unverifiable 也说得通；保留 qualified，标注为边界样本。 |
| 7 | D09 | qualified | unverifiable | qualified | supported | gold_overqualified | revise_supported | 「零样本预测，无需额外训练」是论文明确主张；「语料截止日期未见、无法排除时间泄露」是核实者的未知而非主张省略的条件 → 改 supported，把风险写进 gold_note。 |
| 8 | A18 | qualified | unsupported | qualified | unsupported | gold_ok_model_missed | keep | gold qualified 对：定理只在 JEPA+good views+错配受限下成立；openweb/llm 判 unsupported 把强条件说成「不是定理」，过重。 |
| 9 | E03 | qualified | unverifiable | unverifiable | unsupported | gold_ok_model_missed | keep | gold qualified 对：70% 是本人自述；openweb 判 unsupported 过重（原文确有该采访）。 |
| 10 | A23 | qualified | supported | supported | supported | gold_overqualified | revise_supported | 「predictor 当世界模型用 CEM（V-JEPA 2-AC）」是论文的定义性陈述；动作条件/<62h 后训练是方法细节，不是会让主张误导的省略 → 改 supported。 |
| 11 | C14 | qualified | unverifiable | unverifiable | unsupported | gold_ok_model_missed | keep | gold qualified 对：5×/15 分钟均为 Google 自评/单次评估；openweb 判 unsupported 过重。 |
| 12 | B06 | qualified | unverifiable | unsupported | qualified | gold_ok_model_missed | keep | gold qualified 对：「三维空间推理」非官方原话（官方说装配体零件配合）；openweb 答对 qualified。 |
| 13 | A28 | qualified | qualified | qualified | unsupported | gold_ok_model_missed | keep | gold qualified 对：「随便接个头就能用」夸大 linear probe 普适性；openweb 判 unsupported 过重。 |
| 14 | B02 | qualified | unverifiable | unverifiable | unsupported | gold_ok_model_missed | keep | gold qualified 对：自评基准+50% 进度阈值+对手 4× 超时；openweb 判 unsupported 过重。 |
| 15 | E15 | qualified | unverifiable | unsupported | qualified | gold_ok_model_missed | keep | gold qualified 对：$1 免费额度后按调用计费，是引流话术；openweb 答对 qualified。 |
| 16 | C09 | supported | unverifiable | unverifiable | qualified | gold_ok_model_overqualified | keep | gold supported 对：与 OpenAI 原文一致（agent 用内存反馈现场改 exploit）；openweb 判 qualified 是过度加码。 |
| 17 | F13 | supported | unverifiable | unverifiable | unverifiable | gold_ok_model_missed | keep | gold supported 对（README 30 类）；三臂都 unverifiable，是检索/证据未命中而非 gold 问题。 |
| 18 | F04 | supported | unverifiable | supported | qualified | gold_ok_model_overqualified | keep | gold supported 对（10 个 skill 存在，README 逐项）；openweb 判 qualified 属于模型加码。 |
| 19 | C11 | supported | unverifiable | unverifiable | unverifiable | gold_ok_model_missed | keep | gold supported 对（OpenAI 原文：agent 判断 AVX-512）；三臂 unverifiable 是证据未取到。 |
| 20 | C03 | supported | unverifiable | unverifiable | unverifiable | gold_ok_model_missed | keep | gold supported 对（26 指令/256 寄存器逐字对上原文）；三臂 unverifiable 是 Wayback 快照未被检索到。 |
| 21 | A01 | supported | unverifiable | supported | qualified | rubric_boundary | keep | 「至今没有公开」为时点性主张；gold supported 带检查日期（12-16），openweb 判 qualified 是要求显式时间戳 → 边界样本。 |
| 22 | A22 | supported | qualified | qualified | qualified | gold_ok_model_overqualified | keep | gold supported 对（论文原意）；三臂判 qualified 是过度加码「linear probe 标准但不唯一」。与 A28（中文「随便接个头」）区分开。 |
| 23 | C04 | supported | unverifiable | unverifiable | unverifiable | gold_ok_model_missed | keep | gold supported 对（原文逐字）；三臂 unverifiable 是 Cloudflare 站点未取到。 |
| 24 | F31 | unsupported | unverifiable | unsupported | qualified | gold_ok_model_missed | keep | gold unsupported 对：Wang 原文不是这句（说的是各学科最难问题相对容易，难在领域知识/实验/数据）；openweb 判 qualified 偏软。 |
| 25 | F36 | unverifiable | unverifiable | unverifiable | unsupported | rubric_boundary | keep | 无出处断言：按 SCHEMA 判 unverifiable（ours），openweb 判 unsupported；应在手册写清「无出处→unverifiable，事实错误→unsupported」。 |
| 26 | B11 | unverifiable | unverifiable | unverifiable | qualified | rubric_boundary | keep | 产业观点/预测，无一手数据 → unverifiable 合理；openweb 判 qualified 是把它当成有证据的产业陈述。 |
| 27 | F16 | unverifiable | unverifiable | unsupported | unsupported | rubric_boundary | keep | 观点（「RSI 是主战场」）无证据 → unverifiable；retrieval/openweb 判 unsupported 把观点当错误事实。 |
| 28 | E07 | unverifiable | unverifiable | unverifiable | qualified | rubric_boundary | keep | 推主归纳的工具链（建议/教程类），采访未列 → unverifiable；更恰当的处理是手册里标「建议类非事实主张，默认不纳入可判主张」。 |
| 29 | A10 | unsupported | unverifiable | unverifiable | unsupported | gold_ok_model_missed | keep | gold unsupported 对：只有 #7、#8 merged（#8 默认关闭），其余 open，「全部合入」不实；openweb 答对。 |
| 30 | F24 | unverifiable | unverifiable | unverifiable | qualified | rubric_boundary | keep | 无统计支撑的断言 → unverifiable（ours）/openweb 判 qualified；边界同 F36。 |

## 计数

| root cause | n |
|---|---|
| gold_ok_model_missed | 18 |
| rubric_boundary | 7 |
| gold_ok_model_overqualified | 3 |
| gold_overqualified | 2 |

决定：keep 28 / revise_supported 2。

## 手册修订（已写入 SCHEMA.md §6）

- **实质性门槛（materiality gate）**：判 qualified 之前必须过三问：①条件省略会不会改变「主张是否成立」的判断？②不写它读者会不会得出错误结论？③它是不是主张成立的必要前提？三问全否 → supported（限制写进 gold_note，不进 conditions）。
- **核实者未知 ≠ 被省略条件**：如「找不到语料截止日期/无法排除时间泄露」——未知不改变主张的真值 → supported + gold_note 记风险。
- **方法细节 ≠ 遗漏**：如 V-JEPA 2-AC 的「动作条件/<62h 后训练」是定义性细节 → supported。
- **观点/预测类**（无一手数据）→ unverifiable，不判 unsupported（例：F16、B11）。
- **无出处断言** → unverifiable；只有事实错误/结论超出证据 → unsupported（F36、F24）。
- **建议/教程类**（「怎么做」）默认不纳入可判主张；确需入库时判 unverifiable（E07）。
- **时点性主张**（「至今/目前」）：gold_note 必须写检查日期（A01）。