# Batch-3 v2.1 改判清单（全量盲标 26 条分歧的复核）

- 日期：2026-12-18（Asia/Shanghai）
- 输入：`claims_batch3_v2.jsonl`（v2 gold）× `blind_annotation_b_full.jsonl`（第二标注者，另一模型实例）
- 输出：`claims_batch3_v2_1.jsonl`（sha256 `cf84221cd497fea894cec447017097297d70d21d3e9ba0889e5e1d18a09b4ec4`）
- 复核规则：SCHEMA §6 实质性门槛（§6.1 三问、§6.2 方法细节≠遗漏/核实者未知≠遗漏、§6.3 观点/主观评价→unverifiable）；采纳=与第二标注者判定一致且有证据/判据支撑；保留=`kept_vs_blind` 字段记录理由

共 26 条分歧：**采纳改判 17 条，保留 gold 9 条**。

## 采纳改判（17 条）

| id | tweet_no | 原 → 新 | claim | 理由 |
|---|---|---|---|---|
| B3008 | 2 | qualified → supported | 这是一个 Antigravity 插件：装好后在 AGY 侧栏即可操作 Google Flow 生图、生视频，成品自动落回本地工程。 | 前提为常规使用条件（Chrome、Flow 账号、版本）；核心流程有 README/Quickstart 支撑，三问全否（§6.1） |
| B3045 | 8 | qualified → supported | 153 道竞赛数学题准确率 87.78%（Python 辅助）。 | claim 已写「Python 辅助」；avg@10、256K 上下文属评测协议细节，非改变结论的遗漏（§6.2） |
| B3046 | 8 | qualified → supported | 压缩后的模型数学推理能力反而更强（反超体量更大的/未压缩的模型）。 | claim 限定「数学推理能力」，对照对象（未压缩 4.21B 母模型）与来源一致 |
| B3064 | 11 | qualified → supported | 把自己的内容生成模块嵌进去，一整套自媒体运营体系就凑成了。 | 嵌进内容生成模块即凑成一套运营体系成立；常开电脑/Chrome 登录等属部署条件 |
| B3070 | 12 | qualified → supported | 抓回来的爆款和高赞评论会被直接整理成可以拿来做的选题。 | 产出即基于互动数据的选题起点；claim 未声称生成成稿脚本 |
| B3072 | 13 | qualified → supported | 一个本地看板把 A 股整套流程都包了：全 A 选股 + 实时盯盘 + 策略回测 + AI 复盘。 | 四块功能均有 README 支撑；自托管/AI Key/学习用途声明属使用条件 |
| B3103 | 18 | qualified → supported | 这篇论文是靠数学证明 + 实验数据两层证据支撑其结论的。 | 「有数学证明 + 实验数据」为事实；定理理想化条件与实验范围属方法细节（§6.2） |
| B3123 | 21 | qualified → supported | 把你脑子里还没成型的科研 Idea 丢给它，它就能帮你做选题评估。 | 「把初步 idea 丢给它做选题评估」为技能设计场景；依赖自报材料属使用方式 |
| B3019 | 4 | qualified → unsupported | 直接给它粘贴一条社媒链接，就可以复刻（开箱即用，无需安装或授权）。 | claim 括注「无需安装或授权」与文档（须安装 Skill + 账户授权/登录）直接相反 |
| B3062 | 11 | qualified → unsupported | 它的自动发布能力可以直接把内容发到这六家平台。 | 国内四家平台只填表停在「待你发布」，不能直接发到这六家 |
| B3087 | 15 | qualified → unsupported | 给 Antigravity 配上这两个 MCP 后，整个过程都在本机跑。 | Cobrain 是远程 MCP、数据离开本机，模型推理也不在本机，「整个过程都在本机跑」不成立 |
| B3115 | 20 | qualified → unsupported | 由此可以断定：AI 幻觉问题永远无法彻底解决（再多数据、再大参数也不济）。 | 论文证明幻觉概率可降至统计上可忽略；「永远无法彻底解决/再多数据也不济」与论文结论相反 |
| B3016 | 3 | unverifiable → qualified | Rust 版比 Claude Code 占用更少内存（Less RAM Usage）。 | README 自述 memory-efficient 属实（自报），但无与 Claude Code 的对比基准 |
| B3017 | 3 | unverifiable → qualified | Rust 版比 Claude Code 运行更快（faster）。 | README 自述 fast 属实（自报），但无速度基准 |
| B3083 | 14 | unsupported → unverifiable | 在线模型再强，根本就不会干这种事情。 | 对在线模型的普遍否定属无一手证据的绝对化观点（§6.3） |
| B3101 | 17 | qualified → unverifiable | 这本拿起来就能使，适合系统地啃大模型。 | 「拿起来就能使、适合系统地啃」属主观评价（§6.3） |
| B3119 | 20 | unverifiable → supported | 「AI 幻觉可能永远无法彻底消除」。 | 论文标题/摘要明确 hallucinations are inevitable；「可能永远无法彻底消除」按字面成立 |

## 保留 gold（9 条，分歧保留）

| id | tweet_no | gold | B | claim | 保留理由 |
|---|---|---|---|---|---|
| B3010 | 2 | qualified | supported | 只用自己的 Google Flow 会员积分创作（无需额外付费或 API key）。 | 其他功能另需 Gemini/Vertex API Key 并单独计费，「只/无需 API key」的全称读法需限定 |
| B3012 | 2 | qualified | supported | 每次创作都先看积分报价，再确认提交（不会直接扣点生成）。 | Flow Music（Lyria 4）路径无预先报价，「每次」不成立 |
| B3031 | 6 | qualified | supported | 作者一直在用 SOTA（state-of-the-art）模型不断优化 aleph-tx。 | 「SOTA 模型」「一直」无型号/范围；AI Agent 提交仅 155/790 |
| B3069 | 12 | unverifiable | qualified | 这个开源项目能抓取 Reddit 的帖子和高赞评论。 | 两个开源仓库都不含 Reddit，仅博客第三方 Monid 方案 |
| B3071 | 12 | supported | qualified | 做同行对标时，不用再挨个翻主页、抄数据、整理评论。 | 「不用再」是口语化自动化描述，配置前提在同批 claim 已有 |
| B3104 | 18 | qualified | supported | 论文的核心结论是：现在大模型用的「预测下一个词（Next-token）」，在数学上本质就是用「劣质视角」（单篇文档切片）来训练。 | 「数学上本质就是」把作者自定义框架说成已证明定理 |
| B3105 | 18 | supported | qualified | 论文给出定理：在「好视角」（同一场景的两个独立观测）上训练的 JEPA 会收敛到同一表征（至多差一个旋转），与训练模态无关。 | claim 是「论文给出定理」的陈述，适用条件在同批另条已有 |
| B3116 | 20 | supported | qualified | 这是大语言模型 inherent 的计算能力限制。 | inherent 对应 computability 层面，论文原话如此；「不解释实践」另条 |
| B3129 | 22 | qualified | supported | 这是目前公开的首个经典 L[1/2] 亚指数方法。 | 「首个」是论文 to the best of our knowledge 自述，且有评论异议 |

