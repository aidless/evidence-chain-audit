# -*- coding: utf-8 -*-
"""batch4 gold part b — tweet_no 7–11.

tweet ids:
7  2133122937171677505  (berryxia, AI in Science 数据)
8  2133148413021519918  (0xLogicrw, NaiveAI NaivePilot / Skydive)
9  2133150106799034877  (nftsiy, 弱 nonce 回收私钥)
10 2133150976261365841  (JJBondBuilds, 浙大博一 JEPA 论文)
11 2133151994978386066  (callmejie6, Not Every Token Deserves Softmax / Ark)

证据只引用各自 evidence_deep/<tweet_id>.json 中的页面 URL；快照日期 2026-12-17/18。
"""

# ---- tweet 7 ----
T7_AI = "https://aiinsiders.net/article/google-study-scientists-say-ai-saves-them-8-hours-a-week"
T7_XB = "https://xbreak.ai/zh/echo/google-ai-in-science-verification-bottleneck/"

# ---- tweet 8 ----
T8_163 = "https://c.m.163.com/news/a/LEA4APG205119734.html"
T8_ZAKER = "https://app.myzaker.com/news/article.php?pk=6b23aff18e9f0970ed10d7f3"

# ---- tweet 9 ----
T9_THN = "https://thehackernews.com/2026/12/flawed-signatures-let-researchers.html?hl=en&m=1"
T9_CD = "https://coindoo.com/researchers-recover-crypto-keys-no-quantum-needed/"
T9_SC = "https://seedcrypt.app/blog/weak-nonce-study-410566-private-keys-103-btc-taproot-cardano-solana"

# ---- tweet 10 ----
T10_52 = "https://www.52nlp.cn/ainlp-17eff4c443fcb9fc6993"
T10_42 = "https://ai.42how.com/article/sadl-jepa-representation-collapse-interview"
T10_SF = "https://surfing.salty.vip/zh/posts/20261215-jepa-2026-12-15"

# ---- tweet 11 ----
T11_GOOMBA = "https://goombalab.github.io/blog/2026/ark-part1"
T11_ARXIV = "https://arxiv.org/html/2612.06276v1"
T11_REVIEW = "https://www.zhongzhuzhou.org/blog/2026-12-13-ark-technical-review-en/"

CLAIMS = [
    # ================= tweet 7: 2133122937171677505 =================
    dict(tweet_id="2133122937171677505",
         claim="Google 的研究团队分析了约 100 万次 Gemini 交互。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T7_AI, "kind": "secondary",
                    "note": "报道写研究来自 Google、Google DeepMind 与 MIT FutureTech：'The team analyzed more than 1 million de-identified science interactions with Gemini (spanning the Gemini app, Google’s AI Mode, and the Gemini API)'，此外还有 185,000 条 Antigravity 工作流、22,000 个专用科学工具，并调查了 1,600+ 名科学家。"},
                   {"url": T7_XB, "kind": "secondary",
                    "note": "中文报道复述：'约 100 万次去标识化科研交互来自 Gemini 应用、谷歌 AI Mode 和 Gemini API，另有超过 18.5 万条 Antigravity 智能体科研轨迹……以及覆盖逾 1600 名科学家的调查'。"}],
         gold_note="约 100 万次这一数字与报道一致；原研究为 Google、Google DeepMind、MIT FutureTech 合作，2026-12-15 的 v2《AI in Science: Early Insights》。"),

    dict(tweet_id="2133122937171677505",
         claim="该研究还分析了超过 18.5 万条（Google）Antigravity 智能体科研轨迹。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T7_AI, "kind": "secondary",
                    "note": "'185,000 agentic workflows run in Google Antigravity'。"},
                   {"url": T7_XB, "kind": "secondary",
                    "note": "'超过 18.5 万条 Antigravity 智能体科研轨迹'（与约 100 万次 Gemini 交互并列）"}],
         gold_note="18.5 万条与快照一致；推文原句在「18.5 万条 Antigravity」处被截断，但被引用的 NaiveAI/Alex Imas 原帖也写 185k Antigravity trajectories。"),

    dict(tweet_id="2133122937171677505",
         claim="AI 帮使用它的科学家每周省出约 8 小时（差不多一整个工作日）。",
         claim_type="numeric", verdict="qualified",
         amplification=["condition_omission", "evidence_substitution"],
         conditions=[{"text": "约 8 小时（约 7.8 小时/周）是使用 AI 的约 1,600 名科学家在问卷中「自报」的平均净省时间，属于主观自述而非客观测量；仅约五分之四的 AI 使用者表示省了时间，且报道未说明受访者招募方式、未经独立复现。",
                      "match": ["自报", "问卷", "7.8", "受访", "self-reported", "opinions", "近五分之四", "平均"]}],
         evidence=[{"url": T7_AI, "kind": "secondary",
                    "note": "'Scientists who use AI say it hands them back about eight hours a week'，并明确 'The headline gains come from the survey, so they are opinions, not measurements. Nearly four in five AI-using scientists report saving time'。"},
                   {"url": T7_XB, "kind": "secondary",
                    "note": "'使用 AI 的受访者自报每周平均净省约 7.8 小时'；另有约 50% 的受访者说花在核验 AI 输出上的时间超过所省时间的四分之一。"}],
         gold_note="数字本身能对上（约 8 小时、约 7.8 小时），但它是问卷自报的均值、调查人群是「使用 AI 的科学家」而非全体科学家，原推文按事实陈述读会让人误以为是实测的客观省时。"),

    dict(tweet_id="2133122937171677505",
         claim="有了 AI，科学家连以前做不了、甚至无从下手的研究都能做了。",
         claim_type="capability", verdict="qualified",
         amplification=["condition_omission", "evidence_substitution", "absolute_overclaim"],
         conditions=[{"text": "这一结论来自问卷自述：约三分之二（two-thirds）的 AI 用户说现在能回答过去很难办到甚至无从着手的问题，不是对研究能力提升的客观测量，也不是所有科学家。",
                      "match": ["三分之二", "two-thirds", "自述", "问卷", "受访", "并非所有"]}],
         evidence=[{"url": T7_AI, "kind": "secondary",
                    "note": "'two-thirds say it lets them chase questions they once wrote off as impractical'；另一项相关自述：74% 认为 AI 带来跨学科洞察、69% 认为目标更大胆。"},
                   {"url": T7_XB, "kind": "secondary",
                    "note": "'约三分之二的 AI 用户说，现在能回答过去很难办到甚至无从着手的问题'。"}],
         gold_note="「连以前做不了的研究都能做了」是对约 2/3 受访者自述的绝对化改写；无客观测量支撑，故判 qualified。"),

    dict(tweet_id="2133122937171677505",
         claim="调查显示，更多科学家倾向于选择风险更低的课题。",
         claim_type="comparison", verdict="qualified",
         amplification=["condition_omission", "evidence_substitution"],
         conditions=[{"text": "原始调查问的是感受/自述：38% 的受访者觉得自己被推向更稳妥、可基准化的课题，28% 说自己更愿意冒险；不是对实际选题行为的观测，且 38% 并不过半。",
                      "match": ["38%", "28%", "感受", "nudged", "问卷", "自述", "未过半", "稳妥"]}],
         evidence=[{"url": T7_AI, "kind": "secondary",
                    "note": "'Thirty-eight percent of scientists feel nudged toward safer, benchmarked problems, against 28 percent who say they are pursuing riskier work. That is Google’s own survey reporting a pull toward the measurable.'"},
                   {"url": T7_XB, "kind": "secondary",
                    "note": "'38% 的受访者觉得 AI 让自己偏向稳妥、渐进的课题，28% 觉得自己更愿意冒险。'并提示「把瓶颈后移说成所有实验室的共同经历，就夸大了这组数据」。"}],
         gold_note="38% vs 28% 的数字可对上，但推文把「感到被推向稳妥问题」读成「倾向于选择风险更低课题」，且「更多人」可能被读成多数；这是自报感受、非实际选择。"),

    dict(tweet_id="2133122937171677505",
         claim="沃顿商学院教授 Ethan Mollick 当天分享了这项研究。",
         claim_type="attribution", verdict="unverifiable",
         amplification=["unsourced"], conditions=[],
         evidence=[],
         gold_note="快照三页（AI Insiders、xbreak；unite.ai 抓取为空）都无法证实 Ethan Mollick「当天分享」这一动作/归属：AI Insiders 署名 AI Insiders Staff，称研究由 Google 的 Mihai Codreanu 在 2026-12-15 的博客中总结，全文未提 Ethan Mollick 或沃顿商学院；xbreak 只列 Codreanu、Imas、Mateos-Garcia 等人的报告与 Google 博客。研究与 12 月 15 日 Codreanu 博客总结本身属实；Ethan Mollick 的沃顿身份不在快照中。"),

    # ================= tweet 8: 2133148413021519918 =================
    dict(tweet_id="2133148413021519918",
         claim="NaiveAI 是清华大学副教授代季峰创办的大模型公司。",
         claim_type="entity", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T8_163, "kind": "secondary",
                    "note": "'聚焦 AI4AI 的大模型公司 NaiveAI……其创始人代季峰是清华大学电子工程系长聘副教授……今年 2 月，代季峰创立 NaiveAI'；并称其曾带队研发开源多模态模型 InternVL。"},
                   {"url": T8_ZAKER, "kind": "secondary",
                    "note": "同一篇报道的 ZAKER 转载：'其创始人代季峰是清华大学电子工程系长聘副教授……今年 2 月，代季峰创立 NaiveAI'。"}],
         gold_note="快照用词为「清华大学电子工程系长聘副教授」，推文写「副教授」，属同一事实的简写；创始人与公司定位一致。"),

    dict(tweet_id="2133148413021519918",
         claim="NaiveAI 发布了能够实时操控电脑的智能体产品 NaivePilot 的演示视频。",
         claim_type="entity", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T8_163, "kind": "secondary",
                    "note": "'12 月 16 日……NaiveAI 在 X 上发布两段演示视频，展示了旗下能够实时操控电脑的 AI 智能体 NaivePilot，并将于近期开放内测。'"},
                   {"url": T8_ZAKER, "kind": "secondary",
                    "note": "同报道的 ZAKER 版：'12 月 16 日……NaiveAI 在 X 上发布两段演示视频，展示了旗下能够实时操控电脑的 AI 智能体 NaivePilot'。"}],
         gold_note="推文称「实时交互产品」，快照称「能够实时操控电脑的 AI 智能体」；发布主体、日期（12 月 16 日）与演示视频形式均一致。"),

    dict(tweet_id="2133148413021519918",
         claim="NaiveAI 官方直接宣称其产品「已经搞定了 Skydive」。",
         claim_type="quote", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T8_163, "kind": "secondary",
                    "note": "标题《对标Skydive，NaiveAI端出实机Demo》；正文写 12 月 16 日 NaiveAI 在 X 发布两段演示视频，NaivePilot 能实时操控电脑，但未逐字收录「已经搞定 Skydive」这句话。"},
                   {"url": T8_ZAKER, "kind": "secondary",
                    "note": "ZAKER 转载标题同为《对标Skydive，NaiveAI端出实机Demo》，同样未逐字收录该宣称。"}],
         gold_note="该句是 NaiveAI 在 X 原帖（推文引用的 @naiveailab 2133075433205948916）的原话 'We've already solved Skydive.'；快照新闻页只报道其发布对标 Skydive 的 Demo，未逐字收录该句，属厂商自述、无第三方验证——故只能证实「官方宣称」，不能证实其实际搞定 Skydive。"),

    dict(tweet_id="2133148413021519918",
         claim="NaiveAI 的演示距离 OpenAI 发布实时桌面操控功能 Skydive 仅过去两天。",
         claim_type="date", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T8_163, "kind": "secondary",
                    "note": "'12 月 14 日，OpenAI 推出 Skydive。在 Mac 版 ChatGPT 桌面应用中，用户通过语音或文字下达指令，AI 就能实时操控电脑……'；文章接写 '12 月 16 日……NaiveAI 在 X 上发布两段演示视频'——正好相隔两天。"},
                   {"url": T8_ZAKER, "kind": "secondary",
                    "note": "同报道：'12 月 14 日，OpenAI 推出 Skydive' 与 '12 月 16 日……NaiveAI……发布两段演示视频'。"}],
         gold_note="12 月 14 日 → 12 月 16 日，恰为两天；Skydive 的「实时操控电脑」定位与推文表述一致。"),

    dict(tweet_id="2133148413021519918",
         claim="驱动 NaivePilot 的是一款尚未发布的自研模型。",
         claim_type="capability", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T8_163, "kind": "secondary",
                    "note": "'驱动 NaivePilot 的是一款尚未正式发布的自研模型'（同段还称团队 9 月发布过 Naive-N0.5-Flash）。"},
                   {"url": T8_ZAKER, "kind": "secondary",
                    "note": "'而在此次发布的演示视频及配文中，NaiveAI 还透露了一项新的研发进展，驱动 NaivePilot 的是一款尚未正式发布的自研模型。'"}],
         gold_note="「尚未发布的自研模型」与快照原文一致；未说明模型名称/参数/评测结果，仅厂商自述。"),

    dict(tweet_id="2133148413021519918",
         claim="NaivePilot 将于近期推出，并计划开放内测。",
         claim_type="date", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T8_163, "kind": "secondary",
                    "note": "'并将于近期开放内测'；后文称 '即将开放的内测'，但没有给出具体日期或价格。"},
                   {"url": T8_ZAKER, "kind": "secondary",
                    "note": "同篇：'并将于近期开放内测'。"}],
         gold_note="快照只写「将于近期开放内测」，未给具体日期；「将于近期推出」是同一时间表的转述，无相反证据。"),

    # ================= tweet 9: 2133150106799034877 =================
    dict(tweet_id="2133150106799034877",
         claim="有人扫描了 100 多亿个签名，算出了约 41 万个私钥。",
         claim_type="numeric", verdict="qualified",
         amplification=["condition_omission"],
         conditions=[{"text": "10.7 亿/107 亿条签名来自七个来源：Bitcoin、Ethereum、Solana、Cardano 四个区块链以及 TLS、SSH、DNSSEC 三个互联网协议，并非全是「链上」签名；410,566 个私钥里 394,567 个是 Cardano 上（多为空的一次性）密钥。",
                      "match": ["TLS", "SSH", "DNSSEC", "七个来源", "394,567", "Cardano", "10.7 billion", "410,566", "互联网协议"]}],
         evidence=[{"url": T9_THN, "kind": "secondary",
                    "note": "'Across the whole study, which covered nearly 10.7 billion signatures from seven sources, the researchers recovered 410,566 private keys. Most were empty, single-use keys on the Cardano blockchain.'"},
                   {"url": T9_CD, "kind": "secondary",
                    "note": "'the team scanned 10.7 billion signatures made by about 2 billion keys. The data came from four blockchains, Bitcoin, Ethereum, Solana and Cardano, and from three protocols… TLS…SSH…DNSSEC'；410,566 个私钥中 394,567 来自 Cardano、678 个 Bitcoin Taproot、2,876 个 Solana。"},
                   {"url": T9_SC, "kind": "secondary",
                    "note": "'about 10.7 billion signatures checked, from Bitcoin, Ethereum, Solana, Cardano and three internet protocols (TLS, SSH and DNSSEC); 410,566 private keys recovered.'"}],
         gold_note="107 亿、410,566 都能逐字对上；但「链上 100 多亿」省略了其中含 TLS/SSH/DNSSEC，且 41 万私钥绝大多数是 Cardano 的（多为空的）一次性密钥——这两个口径影响读者对规模的理解。"),

    dict(tweet_id="2133150106799034877",
         claim="这些被算出的私钥在比特币、以太坊、Solana、Cardano 上都有。",
         claim_type="entity", verdict="qualified",
         amplification=["condition_omission"],
         conditions=[{"text": "研究确实扫描了 Bitcoin、Ethereum、Solana、Cardano 四个区块链，但快照报道列出的回收私钥来源是 Bitcoin（678 个 Taproot）、Cardano（394,567）、Solana（2,876）以及互联网服务器（707 个 DNSSEC 等）；Ethereum 只出现在被扫描的链列表中，未见回收私钥的数量。",
                      "match": ["Ethereum", "以太坊", "只出现在", "被扫描", "Bitcoin", "Cardano", "Solana", "DNSSEC", "未列"]}],
         evidence=[{"url": T9_CD, "kind": "secondary",
                    "note": "'The data came from four blockchains, Bitcoin, Ethereum, Solana and Cardano…'；后文分项只有 Cardano 394,567 个、Bitcoin 678 个 Taproot、Solana 2,876 个、互联网 707 个 DNSSEC 等。"},
                   {"url": T9_SC, "kind": "secondary",
                    "note": "'Where the keys were found' 分项：Bitcoin Taproot 678、Cardano 394,567、Solana 2,876、Internet servers（707 个 DNS 等）；未列出 Ethereum 回收的私钥。"}],
         gold_note="「四个链都有」在快照里只有三条链有具体回收记录，以太坊仅有「被扫描」的记录；不能据此断言以太坊也回收到了私钥。"),

    dict(tweet_id="2133150106799034877",
         claim="这些私钥控制的资产加起来约 660 万美元。",
         claim_type="numeric", verdict="qualified",
         amplification=["condition_omission"],
         conditions=[{"text": "约 660 万美元（合计约 658 万美元）是研究截至 2026 年 8 月数据截止日的估值，不是当前市值；其中约 98% 集中在 678 个 Bitcoin Taproot 私钥持有的 102.83 BTC（约 646 万美元），其余约 40.99 万个私钥合计仅约 11.8 万美元。",
                      "match": ["2026 年 8 月", "8 月", "截至", "658", "646", "98%", "118,000", "8 月数据", "数据截止"]}],
         evidence=[{"url": T9_CD, "kind": "secondary",
                    "note": "'When the team’s Bitcoin data ended in August 2026, at block 962,840, those keys still controlled 102.83 BTC. The study valued that balance at roughly $6.46 million of the $6.58 million found across all recovered keys. The remaining 409,888 keys held about $118,000 between them.'"},
                   {"url": T9_SC, "kind": "secondary",
                    "note": "'Money at stake: about $6.6 million at the study's cutoff dates. About 98% of it sat in 678 Bitcoin Taproot keys holding roughly 102.83 BTC in August 2026.'"},
                   {"url": T9_THN, "kind": "secondary",
                    "note": "'The 678 Taproot keys held 98% of the funds controlled by all recovered keys at the end of each data set.'"}],
         gold_note="660 万美元可对上（合计 658 万），但它是 2026 年 8 月的截止估值且 98% 集中于 678 个 BTC 私钥；不写时点与集中度，读者会误以为 41 万个私钥均分这笔钱或以为是最新余额。"),

    dict(tweet_id="2133150106799034877",
         claim="这些资产中包括 103 枚 BTC。",
         claim_type="numeric", verdict="qualified",
         amplification=["condition_omission"],
         conditions=[{"text": "实为 102.83 BTC，是 678 个 Bitcoin Taproot 私钥截至 2026 年 8 月的余额（当时约值 646 万美元，占全部回收私钥资金的约 98%）；它不代表 41 万个私钥的普遍情况。",
                      "match": ["102.83", "678", "2026 年 8 月", "8 月", "Taproot", "98%", "649", "646"]}],
         evidence=[{"url": T9_THN, "kind": "secondary",
                    "note": "标题 'Flawed Signatures Let Researchers Recover 678 Bitcoin Taproot Private Keys That Held 103 BTC'；正文 'Those keys held about 102.83 BTC in August'。"},
                   {"url": T9_CD, "kind": "secondary",
                    "note": "'those keys still controlled 102.83 BTC'（2026 年 8 月，区块 962,840），约值 646 万美元。"},
                   {"url": T9_SC, "kind": "secondary",
                    "note": "'What: … 678 Bitcoin Taproot keys holding roughly 102.83 BTC in August 2026'; 'About 52 signatures per key were enough.'"}],
         gold_note="103 枚 = 102.83 BTC 的四舍五入；时点为 2026 年 8 月、载体是 678 个 Taproot 私钥（只占总私钥数极小部分）。"),

    dict(tweet_id="2133150106799034877",
         claim="这些私钥泄露与量子计算无关，原因是钱包生成的签名随机数（nonce）有缺陷。",
         claim_type="causal", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T9_CD, "kind": "secondary",
                    "note": "'Flawed wallet randomness, not quantum computing, exposed them'；'This study needed only ordinary computers, public data and wallets that chose their secret numbers badly.'"},
                   {"url": T9_SC, "kind": "secondary",
                    "note": "'No maths broken: every key came from badly generated one-time secrets (nonces), not from a weakness in the signature schemes themselves.'"},
                   {"url": T9_THN, "kind": "secondary",
                    "note": "'Bitcoin signatures use a one-time secret number, called a nonce, that must stay unpredictable… The cause appears to be software that did not follow the standard correctly.'"}],
         gold_note="三页来源都明确：与量子计算无关，是钱包实现未按标准生成 nonce（部分固定/重复模式）。"),

    dict(tweet_id="2133150106799034877",
         claim="钱包每签一笔交易都要临时生成一个随机数（nonce）；该随机数若重复或部分可预测，签名就可能泄露私钥。",
         claim_type="definition", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T9_CD, "kind": "secondary",
                    "note": "'Every time a wallet signs a transaction, it combines the private key with a one-time secret number called a nonce. The signature becomes public, so the nonce has to be unpredictable. If a wallet repeats nonces, or produces them with a fixed pattern, each signature leaks a small piece of the key. With enough of those signatures, the key can be calculated outright.'"},
                   {"url": T9_SC, "kind": "secondary",
                    "note": "'Every elliptic curve signature… uses a secret number called a nonce that must be new and unpredictable each time. If the same nonce is used twice, or if part of it is predictable, the signatures themselves leak enough information to rebuild the private key.'"}],
         gold_note="推文在「叫」处截断，此处按标准定义补全；nonce 定义与「重复/可预测则泄密」的机制与快照一致。"),

    # ================= tweet 10: 2133150976261365841 =================
    dict(tweet_id="2133150976261365841",
         claim="宣称「彻底解决 JEPA、LLM 走错了路」的是一位浙江大学计算机学院一年级博士生（孙俊涵）。",
         claim_type="entity", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T10_52, "kind": "secondary",
                    "note": "'浙江大学计算机学院一年级博士生孙俊涵发了一条只有三句话的帖子：「我已经彻底解决了JEPA。一个新时代——多模态时代——正在到来。我会把它开源。」随后又在回复里补了一句：「LLM真的走错路了。」'"},
                   {"url": T10_SF, "kind": "secondary",
                    "note": "'2026 年 12 月 13 日 14:39 UTC，浙江大学计算机学院一年级博士生孙俊涵（X 账号 @DavidSunok47）发帖：「I’ve completely solved JEPA. A new era—the multimodal era—is coming. I will open-source it.」'；并记其本科毕业于浙大竺可桢学院。"}],
         gold_note="「浙大博一学生」「彻底解决 JEPA」可逐字对上。surfing 页提示「LLM 确实走错了路」这句补充系转述来源（未能原帖线程直接核到），52nlp 则直接记载；主帖与身份一致。"),

    dict(tweet_id="2133150976261365841",
         claim="截至 2026 年 12 月 15 日，该学生 12 月 13 日「彻底解决 JEPA」宣称所对应的新论文、代码和权重尚未公开。",
         claim_type="date", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T10_52, "kind": "secondary",
                    "note": "'截至12月15日，这次12月13日宣称的新突破既没有挂出arXiv论文，也没有放开GitHub代码、多模态评测数据或可复现Demo。'"},
                   {"url": T10_SF, "kind": "secondary",
                    "note": "'核验清单：截至 12 月 15 日 18:40 UTC……没有新论文……没有新仓库……没有新权重……五条，今天一条都还没有公开结果。'"}],
         gold_note="这是 2026-12-15 这一时点的状态（快照检查日期 2026-12-17/18）；推文发布于 2026-12-16，称「扒了……论文」，但快照到 12 月 15 日仍未见新论文/代码。"),

    dict(tweet_id="2133150976261365841",
         claim="该学生（孙俊涵）已有公开的 JEPA 相关论文，例如 SADL（其为第一作者）。",
         claim_type="entity", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T10_52, "kind": "secondary",
                    "note": "'2026年11月16日，孙俊涵作为一作发布论文SADL（全称On the Demand-Supply Geometry of Representation Collapse）'；另有 2026 年 7 月的 INTACT 一作论文。"},
                   {"url": T10_42, "kind": "secondary",
                    "note": "'11 月 16 日，浙江大学孙俊涵为第一作者，清华大学助理教授赵昊、浙江大学教授章国锋为通讯作者……发布研究《SADL: On the Demand-Supply Geometry of Representation Collapse》'。"},
                   {"url": T10_SF, "kind": "secondary",
                    "note": "作者名下可核的公开成果有三件：INTACT（7 月 28 日）、SADL（11 月 16 日）、CLEAR-LeWM（12 月 4 日最后推送）。"}],
         gold_note="SADL 为 2026-11-16 公开（arXiv:2611.21596）；INTACT 在 7 月发布。推文说「扒了他论文」未指明是哪一篇，快照不能确定所扒的是 SADL 还是尚未公开的新工作。"),

    dict(tweet_id="2133150976261365841",
         claim="有评论者仅使用「一个正方形」就指出该学生论文里的两个问题。",
         claim_type="claim", verdict="unverifiable",
         amplification=["unsourced"], conditions=[],
         evidence=[],
         gold_note="「一个正方形指出两个问题」出自 JJBond 本人的推文串（本轮输入被截断处之后）；快照三页均无对应内容——52nlp 只列社区两派争议与「证据还没落地/验证尺度差几个量级/语言与符号推理门槛」等核验缺口，surfing 只列五条核验清单，42how 是 SADL 作者访谈，均未出现「正方形」示例。属推主自述的分析，无一手页面可核。"),

    dict(tweet_id="2133150976261365841",
         claim="两个问题中的第一个是「一个正方形是如何发生坍缩的」。",
         claim_type="claim", verdict="unverifiable",
         amplification=["unsourced"], conditions=[],
         evidence=[],
         gold_note="这是推文串第一节的小标题（「1. 一个正方形是如何发生坍缩的？」）；快照三页虽介绍了表征坍缩的定义与 JEPA 的两道工程门槛（52nlp、surfing）和 SADL 的细节（42how），但均未出现「正方形」的构造或「第一个问题」的序号，无法验证这一小标题指称的论证。"),

    dict(tweet_id="2133150976261365841",
         claim="表征坍缩（representation collapse）是指：编码器把不同输入都映射成同一个常数向量（如 0），预测器输出同一向量，预测误差归零，训练看似收敛却什么也没学到。",
         claim_type="definition", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T10_52, "kind": "secondary",
                    "note": "'如果编码器耍滑头，不管输入什么画面都输出同一个常数向量0，预测器只要永远输出0，损失函数瞬间归零，训练看似「完美收敛」，学到的模型却是个彻底的废品。'"},
                   {"url": T10_SF, "kind": "secondary",
                    "note": "'把猫的图、狗的图都写成同一张小纸条，预测误差变成 0。这叫表征坍缩（representation collapse）。'"},
                   {"url": T10_42, "kind": "secondary",
                    "note": "'如果两张有差异的图像经过编码后，得到的表征几乎一样……当许多原本不同的画面都被编码得难以区分，就会出现「表征塌缩」。'"}],
         gold_note="定义性陈述与快照一致；推文正文在「简单解释一下什么叫表征坍缩」处截断，定义按快照中的标准解释补全，未引入新的事实断言。"),

    # ================= tweet 11: 2133151994978386066 =================
    dict(tweet_id="2133151994978386066",
         claim="《Not Every Token Deserves Softmax》是 Albert Gu 团队的新论文，作者包括 Aviv Bick、Arshia Afzal、Roger Waleffe、Eric P. Xing、Albert Gu 等。",
         claim_type="entity", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T11_ARXIV, "kind": "primary",
                    "note": "arXiv:2612.06276v1 [cs.LG] 03 Dec 2026，标题 'Not Every Token Deserves Softmax'，作者 'Aviv Bick, Arshia Afzal, Roger Waleffe, Aakash Lahoti, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro, Eric P. Xing, Albert Gu'。"},
                   {"url": T11_GOOMBA, "kind": "official",
                    "note": "Goomba Lab 博文 'Ark Part-1: Not Every Token Deserves Softmax'，列出论文与代码（github.com/goombalab/ark）。"},
                   {"url": T11_REVIEW, "kind": "secondary",
                    "note": "技术评审页列出的 Paper authors 与 arXiv 一致，包括 Albert Gu，arXiv 2612.06276v1，2026-12-03。"}],
         gold_note="论文名、作者名单与日期可逐字对上；推文括号里称 Albert Gu 为「Mamba 作者」——该身份未在快照页出现（属公开常识，不作为本条判定依据；Albert Gu 确为本论文作者之一）。"),

    dict(tweet_id="2133151994978386066",
         claim="该工作提出 Attention Routing Kernels（Ark）：由学到的路由器按 token 决定条目进入 KV 缓存（走 softmax/指数核）还是压缩进循环状态（走线性核）。",
         claim_type="capability", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T11_GOOMBA, "kind": "official",
                    "note": "'Ark is a new attention layer that decides, token by token, what to retain exactly in a KV cache and what to compress into a recurrent state.' 又名 'Attention Routing Kernels (Ark)'，路由器由 token 的隐状态 r(x_j) 选择两种核。"},
                   {"url": T11_ARXIV, "kind": "primary",
                    "note": "'We introduce Attention Routing Kernels (Ark), which replaces the per-layer split with a learned per-token router. For each token and KV group in each layer, the router decides… kept in the KV cache and read through the exponential kernel, or… folded into a recurrent state and read through the linear kernel.'"}],
         gold_note="方法定义与官方博客/论文一致；路由器在写入时决定、每层每个 KV 组独立，所有 query 同时读两种记忆。"),

    dict(tweet_id="2133151994978386066",
         claim="Transformer 的精确检索能力集中在极少数 Attention Heads 上。",
         claim_type="general", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T11_ARXIV, "kind": "primary",
                    "note": "'Bick et al. (2025c) show that although retrieval depends on exact attention, it runs through only a handful of heads, and within those heads only a few tokens are recalled.'"},
                   {"url": T11_GOOMBA, "kind": "official",
                    "note": "'both Transformers and recurrent models implement retrieval with the same two-step circuit, termed gather-and-aggregate (G&A). It lives in only a few heads'；并引 'keeping attention in only the 2% of heads that run G&A recovers over 95% of the teacher on retrieval-heavy tasks'（RAD）。"}],
         gold_note="「极少数 heads」可对上：论文引用既有工作 Bick et al. 2025c（仅少数 heads 承担精确检索），RAD 实验保留 2% heads 可恢复 >95%。严格说这是前人结论、本文引用而非本文首次发现；推文用「他们发现」易读成新发现。"),

    dict(tweet_id="2133151994978386066",
         claim="这些负责精确检索的 heads 只会精确检索极少数 Token。",
         claim_type="general", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T11_ARXIV, "kind": "primary",
                    "note": "'within those heads only a few tokens are recalled'；并称哪个 few 取决于输入。"},
                   {"url": T11_GOOMBA, "kind": "official",
                    "note": "'retrieval needs only a few, and which few depends on the input'；'every head RAD keeps as attention still caches every token'。"}],
         gold_note="与论文/博客的表述一致；这是 Ark 逐 token 路由的动机（按 token 而非按层决定保留什么）。"),

    dict(tweet_id="2133151994978386066",
         claim="该工作可以让 Transformer「忘掉」约 90% 的 KV 缓存。",
         claim_type="numeric", verdict="qualified",
         amplification=["condition_omission"],
         conditions=[{"text": "90% 是路由器在训练阶段的压缩预算（每条序列至少压缩 90% 的条目，跨全部层与 KV 组汇总），推理时没有硬性上限，保留比例随输入变化（博客示例某个 KV 组约保留 13%，400M 消融实测 10.6%）；论文的约 90% 内存节省（2B 规模 89.2%）指「携带状态」的估算，且只在 400M–2B 参数规模验证。",
                      "match": ["训练预算", "至少压缩 90%", "推理", "13%", "10.6%", "89.2%", "400M", "2B", "汇总"]}],
         evidence=[{"url": T11_GOOMBA, "kind": "official",
                    "note": "'we ask each sequence to compress at least 90% of its entries. The budget only says how much to compress, pooled over all layers and KV groups, never where'；'The cache grows only with the retained set R(t), about a tenth of the tokens at our budget'；示例中一个 KV 组保留约 13%。"},
                   {"url": T11_ARXIV, "kind": "primary",
                    "note": "摘要：'Across 400M–2B parameters, Ark is competitive with Transformers and with hybrids… while storing about 90% and 25–53% less memory, respectively.' 400M 学习路由消融实测保留率 10.6%。"},
                   {"url": T11_REVIEW, "kind": "secondary",
                    "note": "'The table uses target retention, while measured retention can differ: the 400M learned-routing ablation reports 10.6%.' 2B 时 Ark 携带 25.3M 个元素（1.8M recurrent + 23.5M KV），对 RoPE Transformer 234.9M 的缩减约 89.2%；'These ratios concern carried state, not model weights or peak allocated GPU memory.'"}],
         gold_note="「90%」有两层：训练时至少压缩 90% 的条目是预算（可多压，且跨层汇总），推理保留率随输入变化；约 90% 内存缩减是 2B 携带状态的估算、非全部显存，且论文评审页提醒未证明「每个检索任务质量持平」。"),

    dict(tweet_id="2133151994978386066",
         claim="论文自报：在 400M–2B 参数规模上，Ark 与 Transformer 及混合模型的质量相当，同时比 Transformer 少约 90% 存储；64K 上下文下 2B 模型解码比 FlashAttention-4 快 3.8 倍。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": T11_ARXIV, "kind": "primary",
                    "note": "摘要：'Across 400M–2B parameters, Ark is competitive with Transformers and with hybrids that interleave softmax- and linear-attention layers, while storing about 90% and 25–53% less memory, respectively. Ark’s smaller memory thus speeds up long-context decoding: at 64K, the 2B model is 1.8× faster than a GLA hybrid and 3.8× faster than FlashAttention-4.'"},
                   {"url": T11_GOOMBA, "kind": "official",
                    "note": "'Across 400M–2B parameters it is competitive with Transformers and hybrid models while storing a fraction of their memory, and it decodes 3.8× faster than FlashAttention-4 from a 64K-token prompt (2B models, batch 8, 256 generated tokens, one H100).'"},
                   {"url": T11_REVIEW, "kind": "secondary",
                    "note": "独立评审提醒：'It does not establish constant total memory, quality parity on every retrieval task, or accuracy at every context used in the runtime sweep.'"}],
         gold_note="数字是论文自报、可逐字对上（90% 存储缩减、3.8× 速度）；属论文自评且规模只到 2B。第三方评审指出这不等于每个检索任务质量持平或所有上下文都成立，故引用时应注明「论文自报」。"),
]
