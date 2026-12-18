# Batch-3 全量盲标一致性（131 条，v2 gold）

- 日期：2026-12-18（Asia/Shanghai）
- gold：`claims_batch3_v2.jsonl`（131 条，sha256 `e83e619b…a7be`）
- 第二标注者：两个并行子代理 b3-blind-full1 / b3-blind-full2（另一模型实例），按 `blind_annotation_prompt_full_part{1,2}.md` 盲标 `blind_sample_b3_full_part{1,2}.jsonl`（65 + 66 条），只读 claim + 推文 + `evidence_deep`，未看 gold/预测；两半合并为 `blind_annotation_b_full.jsonl`
- 计算：`python3 batch2/agreement_v2.py ../batch3/claims_batch3_v2.jsonl ../batch3/agreement_full.json ../batch3/blind_annotation_b_full.jsonl`（在 `audit` 下执行）

## 结果

- **verdict 一致率 105/131 = 80.2%，Cohen κ = 0.674（< 0.8，未过线）**
- 条件遗漏命中（B 的 omitted_conditions 命中 gold condition）：39/57
- B 分布：{'supported': 78, 'qualified': 24, 'unsupported': 5, 'unverifiable': 24}

| gold 类 | n | 一致率 |
|---|---|---|
| supported | 67 | 0.955 |
| qualified | 36 | 0.500 |
| unsupported | 2 | 0.500 |
| unverifiable | 26 | 0.846 |

混淆矩阵：`{"supported->supported": 64, "qualified->qualified": 18, "qualified->supported": 13, "unverifiable->qualified": 3, "qualified->unsupported": 4, "unverifiable->unverifiable": 22, "unsupported->unsupported": 1, "supported->qualified": 3, "unsupported->unverifiable": 1, "qualified->unverifiable": 1, "unverifiable->supported": 1}`

## 26 条分歧

| id | tweet_no | gold → B | claim | gold_note（截断） | B 理由（截断） |
|---|---|---|---|---|---|
| B3008 | 2 | qualified → supported | 这是一个 Antigravity 插件：装好后在 AGY 侧栏即可操作 Google Flow 生图、生视频，成品自动落回本地工程。 | 插件形态与主流程（侧栏调 Google Flow 生图/生视频、自动取回本地工程）属实，Mac 0.5.3 为稳定版；但依赖 Chrome 界面自动化与一串前提，不是 API；Windows 版仍是 preview，付费生成与新视频自动取回未实测，自动取回还受 30 分钟/唯一匹配/同账号同工程限制。'直接丝滑' 读成全平台开箱即用会误导。 | README/Quickstart：这是 Google Antigravity 插件，在插件面板里用 Google Flow 积分生图/生视频，导入的作品保存在本地工程。 |
| B3010 | 2 | qualified → supported | 只用自己的 Google Flow 会员积分创作（无需额外付费或 API key）。 | Flow 生图/生视频走自己的积分、无需 API Key 属实；但插件其它功能（自动拆层/Omni API/部分工作流、Lyria API）和聊天视频工具另行计费或不用 Flow 积分，另有年龄/地区/订阅条件，不能读成'全程只花 Flow 会员积分'。 | README：用你自己的 Google Flow credits 生图/视频，无需 API key 或 Chrome 扩展；插件 MIT 免费，但需可访问 Flow 的 Google 账号、Chrome、Antigravity 2.34+。 |
| B3012 | 2 | qualified → supported | 每次创作都先看积分报价，再确认提交（不会直接扣点生成）。 | 生图/生视频有明确查价-确认流程；但音乐（Flow Music）路径单次扣点与出歌数量未知、无法先看报价，故'每次'不成立。 | README 说明先 Check credits 查看 exact credit quote、再 Confirm generation（两分钟内一次）才提交扣点。 |
| B3016 | 3 | unverifiable → qualified | Rust 版比 Claude Code 占用更少内存（Less RAM Usage）。 | 只有项目自述式形容词，没有对比数据/测法；搜索结果里的 claude-jr 是另一个项目，不能张冠李戴，故无法证实。 | 该项目 README 只自称 memory-efficient，没有给对比基准；证据里带实测对比数字的是另一仓库 claude-jr，不能算在 claurst 头上。 |
| B3017 | 3 | unverifiable → qualified | Rust 版比 Claude Code 运行更快（faster）。 | 'faster' 属无基准的自述性比较；按项目技术选型可推测但无实测证据，无法证实。 | README 只自称 fast，无基准数据；带速度对比数字的是另一项目 claude-jr。 |
| B3019 | 4 | qualified → unsupported | 直接给它粘贴一条社媒链接，就可以复刻（开箱即用，无需安装或授权）。 | 粘贴链接的工作流真实存在，但入口是安装到 Agent 的 Skill（需 npm 安装+账户授权）或登录后的网页工作台；把'直接粘贴'读成免安装即用会漏掉 Skill 安装与授权前提。 | “粘贴链接即可复刻”成立，但文档明确要求安装 Skill、完成账户授权/登录；claim 括号里“无需安装或授权”与证据相反。 |
| B3031 | 6 | qualified → supported | 作者一直在用 SOTA（state-of-the-art）模型不断优化 aleph-tx。 | 补抓后：仓库确有 AI agent/Claude 参与优化开发的记录（Aleph (AI Agent) 155 次提交；CLAUDE.md/.claude hooks；137 条提交信息含 Claude），核心事实有据；但未说明「SOTA」是哪个模型、AI 参与范围为部分提交，「一直」「不断」为自述，故判 qualified。 | 提交元数据：790 次提交中 155 次作者为 “Aleph (AI Agent)”，137 条 commit message 提及 Claude。 |
| B3045 | 8 | qualified → supported | 153 道竞赛数学题准确率 87.78%（Python 辅助）。 | 87.78% 与 153 题可对上，但省略了 avg@10 采样、256K 上下文上限等评测协议，且纯文本关闭工具为 84.12%；把 87.78% 当单次严格准确率会误导。 | AIME 2024/2025/2026 与 HMMT 共 153 题，开启 Python 代码执行辅助时整体准确率 87.78%。 |
| B3046 | 8 | qualified → supported | 压缩后的模型数学推理能力反而更强（反超体量更大的/未压缩的模型）。 | 反超对象是其未压缩的 4.21B 文本母模型，且限于 AIME/HMMT 等数学竞赛测试与 avg@10 协议；不能读成通用推理能力超越所有更大模型。 | 新闻：无论是否借助工具，3.01B 模型全面反超未压缩的 4.21B 文本母模型。 |
| B3062 | 11 | qualified → unsupported | 它的自动发布能力可以直接把内容发到这六家平台。 | 「自动发布」只覆盖 X/YouTube/知识站；国内四家是半自动（Chrome 插件填表后停在待你发布，需手动点），把它读成六平台全自动发布不成立。 | 称自动发布能直接发到这六家不成立：证据原文对国内四家只做到“填好就停”，需人工点发布。 |
| B3064 | 11 | qualified → supported | 把自己的内容生成模块嵌进去，一整套自媒体运营体系就凑成了。 | 内容生成可接（本地 Agent/发布 skill 写文案），但整套体系依赖常开电脑+专用 Chrome 登录+飞书机器人等部署条件，国内四家还要手动发布；把它说成嵌一块就齐活会低估门槛。 | 原文：开源三块中“发布 skill（给 Claude Code 这类 Agent 用）负责看片、写文案、生成发布工程”，即内容生成模块可自行接入，配合发布/监控构成运营体系。 |
| B3069 | 12 | unverifiable → qualified | 这个开源项目能抓取 Reddit 的帖子和高赞评论。 | 题中项目未指名；在已抓证据里找不到能抓 Reddit 的开源项目，含 Reddit 的只是第三方博客的 Monid 方案，故无法证实。 | Reddit 帖子和高赞评论的抓取在博客的第三方 API 教程里成立，但『这个开源项目能抓 Reddit』在证据里找不到对应仓库。 |
| B3070 | 12 | qualified → supported | 抓回来的爆款和高赞评论会被直接整理成可以拿来做的选题。 | 「生成选题」属实，但产出是选题起点/决策建议，不是可直接拍摄的成品脚本；推文若读成自动产出完整选题方案会高估其能力。 | 博客流程把增速热点、开头字幕钩子与 Reddit 高赞痛点合成为 3 个选题+开头+口播大纲；topic-radar 的 research 也输出选题决定。 |
| B3071 | 12 | supported → qualified | 做同行对标时，不用再挨个翻主页、抄数据、整理评论。 | 把竞品内容/评论的抓取与汇总自动化，确实是这些工具的核心卖点；前提是完成 API key 配置（见第 1 条）。 | 博客确实把翻主页/抄数据/整理评论大幅自动化，但『不用再』是绝对化表述，前期配置、额度与复扫仍是必要条件。 |
| B3072 | 13 | qualified → supported | 一个本地看板把 A 股整套流程都包了：全 A 选股 + 实时盯盘 + 策略回测 + AI 复盘。 | 四块功能确实都有，但它不是装上即用的「看盘软件」：要自托管部署、自配数据/AI 源，且作者明确限定学习研究、禁商用、不含荐股。 | fork README 列出 18 策略扫全 A 股、盘中实时监控/异动、T+1/手续费/滑点/止损回测与盘后 AI 复盘（AI 与数据源需自备 Key）。 |
| B3083 | 14 | unsupported → unverifiable | 在线模型再强，根本就不会干这种事情。 | 这是没有证据的绝对化断言；同一流程说明额度不足时可切 OpenRouter，且工具链本身与是否离线无关。 | 对在线模型的绝对否定没有任何证据支撑。 |
| B3087 | 15 | qualified → unsupported | 给 Antigravity 配上这两个 MCP 后，整个过程都在本机跑。 | 「本机跑」只对本地 MCP 服务成立；MCP 需下载/配置，远程记忆服务会让数据离开本机，且模型推理不在这两个 MCP 里。 | Cobrain 明确是远程记忆服务器、数据离开本机，与『全程本机跑』直接冲突。 |
| B3101 | 17 | qualified → unverifiable | 这本拿起来就能使，适合系统地啃大模型。 | 作为入门教程可用，但并非拿来即用的系统教材：项目不确定、非生产级，且部分章节有硬件门槛。 | 主观评价，无法核实。 |
| B3103 | 18 | qualified → supported | 这篇论文是靠数学证明 + 实验数据两层证据支撑其结论的。 | 「有证明也有实验」属实，但证明是理想化条件下的定理（只对 JEPA），实验是作者自设窄指标（表征与图像编码器对齐度）、无独立复现；按原样读成「LLM 路线已被证明错了/规模无用」会误导。 | AIMag 与 machine.net 都写明论文用理论定理+样本效率/对齐实验数字支撑（作者自测指标、尚无独立复现）。 |
| B3104 | 18 | qualified → supported | 论文的核心结论是：现在大模型用的「预测下一个词（Next-token）」，在数学上本质就是用「劣质视角」（单篇文档切片）来训练。 | 这一「核心结论」是作者在自定义好/坏视角定义下的论证框架：定理只证好视角 JEPA 在理想化条件下的收敛，next-token 归为坏视角是定义性论断；推文用「在数学上本质就是」把它说成已证明的数学事实，需限定。原文此句在「在训」处被截断（见第 6 条）。 | 两篇报道均称论文把 next-token prediction 刻画为在 bad views（同一文档的两段切片）上训练的 JEPA。 |
| B3105 | 18 | supported → qualified | 论文给出定理：在「好视角」（同一场景的两个独立观测）上训练的 JEPA 会收敛到同一表征（至多差一个旋转），与训练模态无关。 | 定理陈述与两篇二手报道一致；其适用前提（population optima、理想化假设）已在第 2 条条件中说明，属定理的适用范围。 | 定理内容（收敛到同一表征、至多差一个旋转、与模态无关）与报道一致，但省略了其理想化成立条件。 |
| B3115 | 20 | qualified → unsupported | 由此可以断定：AI 幻觉问题永远无法彻底解决（再多数据、再大参数也不济）。 | 「必然」成立只限无限输入集上的小概率事件；论文自己的正面结果给出概率可任意接近零，并把失败归因于算法/数据，故「无法彻底解决/绝望」的读法误导。 | 推文把『无限输入集上不可完全消除』推成『再多数据也没用』，而论文明确证明可通过数据与算法把概率降至可忽略。 |
| B3116 | 20 | supported → qualified | 这是大语言模型 inherent 的计算能力限制。 | 「inherent」对应 computability 层面（任意确定性 LM 是可计算映射），论文摘要与 Remark 3/Theorem 8 都这么写。该文同时认为这在实践中不构成不可解问题：它自己证明概率可任意接近 0，因此这条应和上条分开读。 | 论文确有『innate computability limitation』的表述，但同时强调它不解释现实问题，claim 省略了这一限定。 |
| B3119 | 20 | unverifiable → supported | 「AI 幻觉可能永远无法彻底消除」。 | 「可能永远…」属主观判断/预测（论文无此表述），判 unverifiable；可核对的定理只到「无限输入集上无法避免」这一层。 | 论文标题即 Hallucinations are inevitable but can be made statistically negligible，摘要称无限输入集上的幻觉无法完全消除（但概率可近零），『可能永远无法彻底消除』按字面成立。 |
| B3123 | 21 | qualified → supported | 把你脑子里还没成型的科研 Idea 丢给它，它就能帮你做选题评估。 | 「能评估」属实（输入初步/未定型 idea 正是其设计场景，也能先要求重述），但结果高度取决于用户自报的能力/资源与是否有文献检索能力，且只是评审风格判断（含「Reject and Pivot」）而非实验验证或保证可行。 | SKILL.md 说明该技能面向尚未落地的 draft idea，做新颖性/可行性评分并返回 Strong Accept / Accept with Revisions / Reject and Pivot。 |
| B3129 | 22 | qualified → supported | 这是目前公开的首个经典 L[1/2] 亚指数方法。 | 「首个」只是论文自称的最佳知识范围表述（to the best of our knowledge），尚未经独立审查，公开先前成果问题有争议（见博客评论）；推文把它当确定事实，属证据替代。 | 论文自称 to the best of our knowledge 是公开描述的第一个达到 L[1/2] 时间界的经典方法。 |

## 模式

- 分歧方向：qualified→supported 13、qualified→unsupported 4、unverifiable→qualified 3、supported→qualified 3、其余 3 条各 1
- 主线：gold 判 qualified 的 36 条里 B 只同意 18 条（0.5），其中 13 条 B 判 supported——分歧集中在「省略的条件是否改变结论」（实质性门槛/SCHEMA §6.1）的边界；另有 4 条 qualified→unsupported（B 认为限制条件与主张冲突更重）。
- 18 条分歧落在 9 条推文（tweet 2/3/8/11/12/18/20 各 2–3 条），其余 13 条推文零分歧。
- 旧的 36 条分层样本（v1 gold/旧证据，κ=0.803，见 `AGREEMENT.md`）含 4 条 tweet 6 陈述；t6 证据补抓后该样本的 4 条已过时，**现行一致性以本全量 131 条为准**。

## 备注

- `blind_sample_b3_full*.jsonl` 的 `evidence_urls` 列的是该推文 `evidence_deep` 的全部有正文页面（不是 gold 选中的 evidence 子集），避免「gold evidence 为空」一类信息泄漏；盲标者按 prompt 读同一 `evidence_deep` 文件判。
- 同一批盲标结果限制在旧 36 条 sample 的 id 上（v2 gold）：一致率 80.6%、κ=0.709（`agreement_subset36_v2.json`）——与全量 131 条（κ=0.674）接近，说明 v1 时 36 条样本的 κ=0.803 含 v1 gold/旧证据的口径差异。
- 本报告未按盲标改判 gold：26 条分歧保留（gold 判法），改判与否留待下一轮决定。

## v2.1 复核结果（2026-12-18 09:16）

- 26 条分歧逐条复核：采纳第二标注者判定 17 条（见 `DECISIONS_v2_1.md`），保留 gold 9 条 → `claims_batch3_v2_1.jsonl`（sha `cf84221c…b4ec`，`agreement_full_v2_1.json`）。
- v2.1 一致性：**122/131 = 93.1%，Cohen κ = 0.882**（v2：80.2% / 0.674）；per_gold_class：supported 0.961 / qualified 0.800 / unsupported 1.000 / unverifiable 0.960；条件命中 39/46。
- 余 9 条分歧（gold 保留）：B3010、B3012、B3031、B3069、B3071、B3104、B3105、B3116、B3129。
- 注意：κ 的提升来自按第二标注者判定改判，属选择性复核；第二标注者为模型实例，非独立第三标注/人工。
