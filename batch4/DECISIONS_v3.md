# Batch-4 v3 改判清单（保留 16 条分歧：三标多数票）

- 日期：2026-12-18（Asia/Shanghai）
- 输入：`claims_batch4_v2.jsonl`（v2 gold）× `blind_annotation_b_full.jsonl`（盲标 B）× `third_annotator_kept16_qwen.jsonl`（Qwen4-35B-A3B，16/16）
- 输出：`claims_batch4_v3.jsonl`（sha256 `295f589e98a9aeb90dfd32a36b2fc26e587f45422933f0861da90b81267505f5`）
- 规则（预先固定，与 batch3 v2.2 相同）：{v2 gold, B, Qwen} 三票，某判定需 2/3 票才翻；三票各一保留现行 gold。改判为 supported 清空 conditions/amplification（旧条件存 `reclassified_from_conditions`）；改判为 unverifiable 且无 conditions 时 amplification 置 `unsourced`。
- 各标注者都是模型实例，不是人。

| id | tweet_no | v2 gold | B | Qwen | 结果 | claim |
|---|---|---|---|---|---|---|
| B4002 | 1 | qualified | supported | supported | supported | 2026 年是 Web3 安全史上损失最惨重的一年，损失达 96.2 亿美元。 |
| B4007 | 2 | supported | unverifiable | unverifiable | unverifiable | 「吃屁（Dust-eating）」指追热点、吸别人「汽车尾气」式的跟风行为。 |
| B4035 | 6 | unverifiable | qualified | qualified | qualified | 2025 年 10 月之后，Anthropic 自家模型的迭代速度直接翻倍。 |
| B4072 | 12 | unverifiable | unsupported | unsupported | unsupported | 全网刷屏的“孙圣”致敬帖“彻底反转”，舆论因此认定孙俊涵名不副实。 |
| B4074 | 13 | qualified | unverifiable | unverifiable | unverifiable | 单纯利用 AI 降本增效，已经无法充分释放模型快速迭代所带来的生产力。 |
| B4085 | 15 | qualified | supported | supported | supported | 这个“Claude 智能体发现酶系统”的故事出自 Anthropic 的最新播客。 |
| B4116 | 20 | qualified | supported | supported | supported | 在 48 小时测试中，5 组外部研究人员用 Gemini Titanium 挖出并报告了 100 多个零日漏洞。 |
| B4016 | 3 | qualified | unverifiable | qualified | qualified | 用户也持续为情绪价值买单。 |
| B4039 | 7 | qualified | supported | qualified | qualified | AI 帮使用它的科学家每周省出约 8 小时（差不多一整个工作日）。 |
| B4040 | 7 | qualified | supported | qualified | qualified | 有了 AI，科学家连以前做不了、甚至无从下手的研究都能做了。 |
| B4041 | 7 | qualified | supported | qualified | qualified | 调查显示，更多科学家倾向于选择风险更低的课题。 |
| B4045 | 8 | supported | unverifiable | unsupported | supported | NaiveAI 官方直接宣称其产品「已经搞定了 Skydive」。 |
| B4089 | 15 | qualified | supported | qualified | qualified | Claude 挖出了一个“以前没人完整描述过的酶系统”，而且它长得跟 CRISPR 很像。 |
| B4095 | 16 | qualified | unverifiable | supported | qualified | 该演讲给出的数据是：一次通过的错误减少 97%，验收提速 30%。 |
| B4099 | 17 | unsupported | qualified | unsupported | unsupported | 只要一行推理代码（one-line inference hack），就能让任意冻结 AI 模型“思考两次”。 |
| B4104 | 18 | supported | qualified | unverifiable | supported | 该指数显示 AI 生成代码的占比已接近七成：2026 年 10 月 AI 撰写代码占合并代码的 69.7%。 |

## 翻判（7 条）

| id | 原 → 新 | 依据 |
|---|---|---|
| B4002 | qualified → supported | B 与 Qwen 同判 supported（2/3）：96.2 亿是 CertiK 报告原文 headline，口径细节属方法/范围细节 |
| B4007 | supported → unverifiable | B 与 Qwen 同判 unverifiable（2/3）：作者自造术语的定义在证据中没有一手来源 |
| B4035 | unverifiable → qualified | B 与 Qwen 同判 qualified（2/3）：AECI 年增速 15.3→~33（约 2.16 倍）来自 X 帖附图解读，非官方数据，需限定 |
| B4072 | unverifiable → unsupported | B 与 Qwen 同判 unsupported（2/3）：证据只显示质疑，未出现「致敬帖」「彻底反转」或「舆论认定」 |
| B4074 | qualified → unverifiable | B 与 Qwen 同判 unverifiable（2/3）：「已经无法充分释放」是作者判断，无一手数据可证 |
| B4085 | qualified → supported | B 与 Qwen 同判 supported（2/3）：故事确出自 Anthropic 播客（第 2 集原始故事、第 3 集后续），claim 未称「首发/最新发现」 |
| B4116 | qualified → supported | B 与 Qwen 同判 supported（2/3）：48h/5 组/100+ 多零日漏洞有 Google 及多家媒体一致报道，厂商自述不改变 claim 真值 |

## 保留（9 条）

| id | gold | 依据 |
|---|---|---|
| B4016 | qualified | Qwen 与 v2 gold 同判 qualified（2/3）：11 月伴侣类收入环比 −14.2%，「持续」需限定时点与口径 |
| B4039 | qualified | Qwen 与 gold 同判 qualified（2/3）：约 8 小时是 1,600 名科学家的问卷自报均值 |
| B4040 | qualified | Qwen 与 gold 同判 qualified（2/3）：约 2/3 受访者自述，非客观测量 |
| B4041 | qualified | Qwen 与 gold 同判 qualified（2/3）：38% vs 28% 是自报感受且 38% 未过半 |
| B4045 | supported | 三票各一（gold supported / B unverifiable / Qwen unsupported），按规则保留 gold |
| B4089 | qualified | Qwen 与 gold 同判 qualified（2/3）：官方是 novel enzyme system，酶此前已被描述且功能未知 |
| B4095 | qualified | 三票各一（gold qualified / B unverifiable / Qwen supported），按规则保留 gold |
| B4099 | unsupported | Qwen 与 gold 同判 unsupported（2/3）：「一行代码」「任意冻结模型」超出证据 |
| B4104 | supported | 三票各一（gold supported / B qualified / Qwen unverifiable），按规则保留 gold |

## 注意

- 这是按标注者多数票的又一次选择性复核；κ 抬升不是独立一致性。
- B4002、B4085、B4116 由 qualified 翻 supported 清空条件（旧条件保留在 `reclassified_from_conditions`）；B4007 supported→unverifiable 加 `unsourced`；B4035、B4072、B4074 保留原有 conditions。
- v2 冻结保留；本文件只改上述 7 条。

