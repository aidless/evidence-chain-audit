# Batch-4 全量盲标一致性（132 条）

- 日期：2026-12-18（Asia/Shanghai）
- gold：`claims_batch4.jsonl`（132 条，sha256 `d1824e56…a33b`）
- 第二标注者：两个并行子代理 b4-blind1 / b4-blind2（另一模型实例），按 `blind_annotation_prompt_full_part{1,2}.md` 盲标 `blind_sample_b4_full_part{1,2}.jsonl`（66 + 66 条），只读 claim + 推文 + `evidence_deep`，未看 gold/预测；两半合并为 `blind_annotation_b_full.jsonl`

## 结果

- **verdict 一致率 109/132 = 82.6%，Cohen κ = 0.697**（< 0.8）
- 条件遗漏命中（B 的 omitted_conditions 命中 gold condition）：36/67
- B 分布：{'supported': 83, 'unverifiable': 31, 'qualified': 14, 'unsupported': 4}

| gold 类 | n | 一致率 |
|---|---|---|
| supported | 74 | 0.946 |
| qualified | 26 | 0.385 |
| unsupported | 4 | 0.750 |
| unverifiable | 28 | 0.929 |

混淆矩阵：`{"supported->supported": 70, "qualified->supported": 13, "unverifiable->unverifiable": 26, "supported->unverifiable": 2, "qualified->qualified": 10, "supported->qualified": 2, "qualified->unverifiable": 3, "unverifiable->qualified": 1, "unverifiable->unsupported": 1, "unsupported->unsupported": 3, "unsupported->qualified": 1}`

## 23 条分歧

| id | tweet_no | gold → B | claim（截断） |
|---|---|---|---|
| B4002 | 1 | qualified → supported | 2026 年是 Web3 安全史上损失最惨重的一年，损失达 96.2 亿美元。 |
| B4007 | 2 | supported → unverifiable | 「吃屁（Dust-eating）」指追热点、吸别人「汽车尾气」式的跟风行为。 |
| B4014 | 3 | supported → qualified | 11 月榜单中，情感陪伴品类仍有新产品跑出来并进入收入榜前列（如 Whispy、Heyyyy 等）。 |
| B4016 | 3 | qualified → unverifiable | 用户也持续为情绪价值买单。 |
| B4022 | 4 | qualified → supported | 该报告分析了 18.5 万条 AI Agent 执行轨迹。 |
| B4028 | 5 | qualified → supported | 该员工的下一步采购清单里写的是太阳能电池板和离线 AI 模型。 |
| B4035 | 6 | unverifiable → qualified | 2025 年 10 月之后，Anthropic 自家模型的迭代速度直接翻倍。 |
| B4039 | 7 | qualified → supported | AI 帮使用它的科学家每周省出约 8 小时（差不多一整个工作日）。 |
| B4040 | 7 | qualified → supported | 有了 AI，科学家连以前做不了、甚至无从下手的研究都能做了。 |
| B4041 | 7 | qualified → supported | 调查显示，更多科学家倾向于选择风险更低的课题。 |
| B4045 | 8 | supported → unverifiable | NaiveAI 官方直接宣称其产品「已经搞定了 Skydive」。 |
| B4049 | 9 | qualified → supported | 有人扫描了 100 多亿个签名，算出了约 41 万个私钥。 |
| B4051 | 9 | qualified → supported | 这些私钥控制的资产加起来约 660 万美元。 |
| B4052 | 9 | qualified → supported | 这些资产中包括 103 枚 BTC。 |
| B4072 | 12 | unverifiable → unsupported | 全网刷屏的“孙圣”致敬帖“彻底反转”，舆论因此认定孙俊涵名不副实。 |
| B4074 | 13 | qualified → unverifiable | 单纯利用 AI 降本增效，已经无法充分释放模型快速迭代所带来的生产力。 |
| B4085 | 15 | qualified → supported | 这个“Claude 智能体发现酶系统”的故事出自 Anthropic 的最新播客。 |
| B4089 | 15 | qualified → supported | Claude 挖出了一个“以前没人完整描述过的酶系统”，而且它长得跟 CRISPR 很像。 |
| B4095 | 16 | qualified → unverifiable | 该演讲给出的数据是：一次通过的错误减少 97%，验收提速 30%。 |
| B4099 | 17 | unsupported → qualified | 只要一行推理代码（one-line inference hack），就能让任意冻结 AI 模型“思考两次”。 |
| B4104 | 18 | supported → qualified | 该指数显示 AI 生成代码的占比已接近七成：2026 年 10 月 AI 撰写代码占合并代码的 69.7%。 |
| B4110 | 19 | qualified → supported | 中国团队将超导转变起始温度推进到 270 K 以上，刷新了高压超导温度纪录。 |
| B4116 | 20 | qualified → supported | 在 48 小时测试中，5 组外部研究人员用 Gemini Titanium 挖出并报告了 100 多个零日漏洞。 |

模式：qualified→supported 13、qualified→unverifiable 3、supported→unverifiable 2、supported→qualified 2、unverifiable→qualified 1、unverifiable→unsupported 1、unsupported→qualified 1。
未按盲标改判 gold（batch4 仅复现 + 盲标；κ=0.697 与 batch3 v2 的 0.674 同量级）。

## v2（2026-12-18）：23 条分歧复核改判后

- 改判 7 条（B4014 supported→qualified；B4022、B4028、B4049、B4051、B4052、B4110 qualified→supported），保留 16 条；见 `DECISIONS_v2.md`。
- v2 gold（`claims_batch4_v2.jsonl`）与 B 的一致率 **116/132 = 87.9%，κ=0.782**（v1：82.6% / 0.697）；余 16 条分歧（`agreement_full_v2.json`）。
- κ 抬升来自按第二标注者改判的选择性复核，不是独立一致性。
