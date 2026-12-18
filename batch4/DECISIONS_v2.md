# Batch-4 v2 改判清单（全量盲标 23 条分歧的复核）

- 日期：2026-12-18（Asia/Shanghai）
- 输入：`claims_batch4.jsonl`（v1 gold）× `blind_annotation_b_full.jsonl`（第二标注者，另一模型实例，132 条全量）
- 输出：`claims_batch4_v2.jsonl`（sha256 `d36ab9906b46bc78671f33f5d069abe3eaef148064c2c60c7dc380b9c2011722`）
- 复核规则：SCHEMA §6 实质性门槛（§6.1 三问、§6.2 方法细节≠遗漏、§6.3 观点/无出处→unverifiable、结论超出证据→unsupported）；采纳=与第二标注者判定一致且有证据/判据支撑；保留=`kept_vs_blind` 记录理由

共 23 条分歧：**采纳改判 7 条，保留 gold 16 条**。

## 采纳改判（7 条）

| id | tweet_no | 原 → 新 | claim | 理由 |
|---|---|---|---|---|
| B4014 | 3 | supported → qualified | 11 月榜单中，情感陪伴品类仍有新产品跑出来并进入收入榜前列（如 Whispy、Heyyyy 等）。 | 报道只称 Whispy、Heyyyy 为榜单「新面孔」并给出增长，未说明是 11 月新发布产品；同期品类订阅收入环比 −14.0%，属品类内换血。按原样读「新产品」会误导 → qualified（definition_stretch） |
| B4022 | 4 | qualified → supported | 该报告分析了 18.5 万条 AI Agent 执行轨迹。 | 官方原文 185,000 Google Antigravity agentic scientific workflows；数量一致，「执行轨迹」是口语化转译，平台/科研限定不改变该句成立（§6.1 三问全否） |
| B4028 | 5 | qualified → supported | 该员工的下一步采购清单里写的是太阳能电池板和离线 AI 模型。 | claim 只说清单里有太阳能电池板和离线 AI 模型，未称「只有」；星链与枪支的省略不改变该句真值（§6.1） |
| B4049 | 9 | qualified → supported | 有人扫描了 100 多亿个签名，算出了约 41 万个私钥。 | 10.7 亿条签名与 410,566 个私钥均能对上；TLS/SSH/DNSSEC 混入与多数为 Cardano 空钥不改变「扫描 100 多亿、算出约 41 万」这句本身（claim 未写「链上」） |
| B4051 | 9 | qualified → supported | 这些私钥控制的资产加起来约 660 万美元。 | 约 658 万美元可对上；时点与 98% 集中度不改变「加起来约 660 万美元」这个和 |
| B4052 | 9 | qualified → supported | 这些资产中包括 103 枚 BTC。 | 102.83 BTC 四舍五入为 103 枚；时点/载体不改变「包括 103 枚 BTC」 |
| B4110 | 19 | qualified → supported | 中国团队将超导转变起始温度推进到 270 K 以上，刷新了高压超导温度纪录。 | claim 已写「高压超导温度纪录」；187–272 GPa 属方法细节，不改变该句成立（§6.1） |

## 保留 gold（16 条，分歧保留）

| id | tweet_no | gold | B | claim | 保留理由 |
|---|---|---|---|---|---|
| B4002 | 1 | qualified | supported | 2026 年是 Web3 安全史上损失最惨重的一年，损失达 96.2 亿美元。 | 96.2 亿是 CertiK 口径的毛损失（含已冻结/追回 33 亿美元以上）、截至 12-14，且为厂商自报；按原样读会成全年净损失 |
| B4007 | 2 | supported | unverifiable | 「吃屁（Dust-eating）」指追热点、吸别人「汽车尾气」式的跟风行为。 | 「吃屁」是推文作者自造的口语定义，按 §6.3 定义性陈述判 supported；证据页无该词不构成反证 |
| B4016 | 3 | qualified | unverifiable | 用户也持续为情绪价值买单。 | 11 月伴侣类收入环比 −14.2%、头部靠少数重度付费用户支撑，「持续」需限定时点与口径；qualified 成立 |
| B4035 | 6 | unverifiable | qualified | 2025 年 10 月之后，Anthropic 自家模型的迭代速度直接翻倍。 | 「翻倍」仅来自 X 帖附图 1（Digg 转述），无官方数据，属无一手来源断言 → unverifiable（§6.3） |
| B4039 | 7 | qualified | supported | AI 帮使用它的科学家每周省出约 8 小时（差不多一整个工作日）。 | 约 8 小时是 1,600 名使用 AI 的科学家问卷自报均值，非客观测量；按原样读会当成实测省时 |
| B4040 | 7 | qualified | supported | 有了 AI，科学家连以前做不了、甚至无从下手的研究都能做了。 | 「连以前做不了、无从下手都能做」是对约 2/3 受访者自述的绝对化改写 |
| B4041 | 7 | qualified | supported | 调查显示，更多科学家倾向于选择风险更低的课题。 | 38% vs 28% 是自报感受且 38% 未过半；「更多科学家倾向于」易读成多数，qualified 成立 |
| B4045 | 8 | supported | unverifiable | NaiveAI 官方直接宣称其产品「已经搞定了 Skydive」。 | NaiveAI 官方推文原话 'We've already solved Skydive.'（tweets.jsonl 的 quoted 字段）可直接核对，「官方直接宣称」属实 |
| B4072 | 12 | unverifiable | unsupported | 全网刷屏的“孙圣”致敬帖“彻底反转”，舆论因此认定孙俊涵名不副实。 | 「致敬帖彻底反转」「舆论认定名不副实」无来源可证，报道只显示质疑与部分正面评价并存 → unverifiable（§6.3） |
| B4074 | 13 | qualified | unverifiable | 单纯利用 AI 降本增效，已经无法充分释放模型快速迭代所带来的生产力。 | 「已经无法充分释放」省略高绩效企业重构流程仍能获回报的反例与 2025 截面调查口径，qualified 成立 |
| B4085 | 15 | qualified | supported | 这个“Claude 智能体发现酶系统”的故事出自 Anthropic 的最新播客。 | 故事来自 12-11 第 2 集（旧研究复盘），推文时最新为第 3 集，「最新播客」时间错位 |
| B4089 | 15 | qualified | supported | Claude 挖出了一个“以前没人完整描述过的酶系统”，而且它长得跟 CRISPR 很像。 | 官方是 novel enzyme system；TNW 称酶本身此前已描述，且功能未知、属待验证 conjecture，「以前没人完整描述过」需限定 |
| B4095 | 16 | qualified | unverifiable | 该演讲给出的数据是：一次通过的错误减少 97%，验收提速 30%。 | 97%/30% 是演讲方自报、无口径与基线（推文以「数据」呈现）；数字有来源，判 qualified 而非 unverifiable |
| B4099 | 17 | unsupported | qualified | 只要一行推理代码（one-line inference hack），就能让任意冻结 AI 模型“思考两次”。 | 「一行代码」「任意冻结模型」与论文（需选层区间/正则化超参、仅约 7 个模型族）相反，结论超出证据 → unsupported |
| B4104 | 18 | supported | qualified | 该指数显示 AI 生成代码的占比已接近七成：2026 年 10 月 AI 撰写代码占合并代码的 69.7%。 | 69.7% 在 Atlassian AI SDLC 指数逐字对上，claim 明写「该指数显示」；自报口径属方法细节（§6.2） |
| B4116 | 20 | qualified | supported | 在 48 小时测试中，5 组外部研究人员用 Gemini Titanium 挖出并报告了 100 多个零日漏洞。 | 48h/5 组/100+ 均为 Google 自述（CNBC/TNW 标注为 Google 称），漏洞仍在披露流程，无独立复现；qualified 成立 |

## 注意

- 这是按第二标注者判定对 23 条分歧的复核（像 batch3 v2.1），不是独立一致性；改判后 κ 抬升属选择性复核。
- B4014 是唯一 supported→qualified 翻判：条件与 amplification 是本次按 B 的 omitted_conditions 写入的。其余 6 条 qualified→supported 清空 conditions（旧条件存 `reclassified_from_conditions`）。
- batch4 的 gold 由 4 个子代理起草，此前只做过结构校验；本次复核只动这 23 条，其余 109 条未逐条独立复核。

