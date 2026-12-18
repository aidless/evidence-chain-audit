# Batch-4 第三标注（Qwen4-35B-A3B）：16 条保留分歧复核

- 日期：2026-12-18
- 输入：`claims_batch4_v2.jsonl`（16 条 v2 保留分歧：gold ≠ 盲标 B）、`blind_annotation_b_full.jsonl`、`third_annotator_kept16_qwen.py`（与 batch3 kept9 同款 prompt/证据口径：evidence_deep 截断 6000 字符 + claim + 推文）
- 输出：`third_annotator_kept16_qwen.jsonl`（16/16）
- 模型：`modelscope/Qwen/Qwen4-35B-A3B`（本地网关），与 gold/盲标不同模型家族；是模型实例，不是人。

## 结果

- 与 v2 gold 一致 **6/16**（一致率 37.5%，Cohen κ = 0.09）
- 与盲标 B 一致 **7/16**（一致率 43.8%，Cohen κ = 0.25）
- 与两者都不一致：3/16
- 分布：{'supported': 4, 'unverifiable': 3, 'qualified': 6, 'unsupported': 3}

## 每条判定（三标：v2 gold / B / Qwen）与多数票

| id | tweet_no | v2 gold | 盲标 B | Qwen | 三票多数 | 多数结果 | claim |
|---|---|---|---|---|---|---|---|
| B4002 | 1 | qualified | supported | supported | supported | 翻 | 2026 年是 Web3 安全史上损失最惨重的一年，损失达 96.2 亿美元。 |
| B4007 | 2 | supported | unverifiable | unverifiable | unverifiable | 翻 | 「吃屁（Dust-eating）」指追热点、吸别人「汽车尾气」式的跟风行为。 |
| B4016 | 3 | qualified | unverifiable | qualified | qualified | 保留 | 用户也持续为情绪价值买单。 |
| B4035 | 6 | unverifiable | qualified | qualified | qualified | 翻 | 2025 年 10 月之后，Anthropic 自家模型的迭代速度直接翻倍。 |
| B4039 | 7 | qualified | supported | qualified | qualified | 保留 | AI 帮使用它的科学家每周省出约 8 小时（差不多一整个工作日）。 |
| B4040 | 7 | qualified | supported | qualified | qualified | 保留 | 有了 AI，科学家连以前做不了、甚至无从下手的研究都能做了。 |
| B4041 | 7 | qualified | supported | qualified | qualified | 保留 | 调查显示，更多科学家倾向于选择风险更低的课题。 |
| B4045 | 8 | supported | unverifiable | unsupported | — | 保留（三票各一） | NaiveAI 官方直接宣称其产品「已经搞定了 Skydive」。 |
| B4072 | 12 | unverifiable | unsupported | unsupported | unsupported | 翻 | 全网刷屏的“孙圣”致敬帖“彻底反转”，舆论因此认定孙俊涵名不副实。 |
| B4074 | 13 | qualified | unverifiable | unverifiable | unverifiable | 翻 | 单纯利用 AI 降本增效，已经无法充分释放模型快速迭代所带来的生产力。 |
| B4085 | 15 | qualified | supported | supported | supported | 翻 | 这个“Claude 智能体发现酶系统”的故事出自 Anthropic 的最新播客。 |
| B4089 | 15 | qualified | supported | qualified | qualified | 保留 | Claude 挖出了一个“以前没人完整描述过的酶系统”，而且它长得跟 CRISPR 很像。 |
| B4095 | 16 | qualified | unverifiable | supported | — | 保留（三票各一） | 该演讲给出的数据是：一次通过的错误减少 97%，验收提速 30%。 |
| B4099 | 17 | unsupported | qualified | unsupported | unsupported | 保留 | 只要一行推理代码（one-line inference hack），就能让任意冻结 AI 模型“思考两次”。 |
| B4104 | 18 | supported | qualified | unverifiable | — | 保留（三票各一） | 该指数显示 AI 生成代码的占比已接近七成：2026 年 10 月 AI 撰写代码占合并代码的 69.7%。 |
| B4116 | 20 | qualified | supported | supported | supported | 翻 | 在 48 小时测试中，5 组外部研究人员用 Gemini Titanium 挖出并报告了 100 多个零日漏洞 |

## 多数票预演：若按 batch3 v2.2 同款多数规则（{v2 gold, B, Qwen}，严格过半才翻；平票保留 gold）

- 翻判 **7 条**：
  - B4002: qualified → supported
  - B4007: supported → unverifiable
  - B4035: unverifiable → qualified
  - B4072: unverifiable → unsupported
  - B4074: qualified → unverifiable
  - B4085: qualified → supported
  - B4116: qualified → supported
- 保留 **9 条**：B4016, B4039, B4040, B4041, B4045, B4089, B4095, B4099, B4104
- 翻判方向：7 条翻判全部与 B 的判定一致（= B+Qwen 联合 vs gold）——batch4 与 batch3 一样，第三标注多数票倾向 B。

## 限制

- Qwen 的 verdict 分布与 gold/B 都不同（Qwen qualified 6、supported 4、unverifiable 3、unsupported 3），κ 低（vs gold 0.09、vs B 0.25）——三标语料本来就分歧大。
- 2026-12-18 11:42 已按上述多数票生成 **batch4 v3**（`reclassify_v3.py` → `claims_batch4_v3.jsonl`，sha `295f589e…05f5`，分布 81/18/5/28，κ=0.876）；v2 冻结保留。
- 第三标注者也是模型实例，不是人。
