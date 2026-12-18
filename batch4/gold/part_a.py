# -*- coding: utf-8 -*-
"""batch4 gold sub-claims, part A: tweets 1-6 (tweet_no 1..6).

tweet ids: 2132838114246738328, 2132883413518672260, 2133062443819839576,
2133077580785897499, 2133080468325302604, 2133117428129534328.

Written only from the batch4 evidence_deep snapshots (retrieved 2026-12-18);
no new sources. Snapshot / time-point figures are as of 2026-12-17/18.
"""

# ---- tweet 1: CertiK ----
CERTIK_PAGE = "https://www.certik.com/certik-report/hack3d/certik-hack3d-2026-report"
CERTIK_PDF = ("https://assets.ctfassets.net/v0qht4wq59vi/6aLUCaVi3WPxFNl0oiweRB/"
              "b4007583c508208b3e05e3f51aa58122/CertiK_Hack3D_2026__Report_English.pdf")
CWD = ("https://cryptowatchdesk.com/news/certik-hack3d-2026-record-9-62-billion-losses-850-"
       "incidents-binance-two-thirds-exploits-7-76-billion-wallet-compromises-981-million")

# ---- tweet 2: LanceZPF1 ----
YUNQI = "https://elsewhere.news/en/yunqipartners/fomo"
QBIT = "https://www.qbitai.com/2026/11/508466.html"
VERGE = "https://www.theverge.com/column/841207/ai-neurips-2025"

# ---- tweet 3: Evie_Build2026 ----
FF_1215 = "https://ffcap.cn/research/20261215a0d0s800"
FF_1207 = "https://ffcap.cn/research/20261207a0bm3g00"
KR36 = "https://36kr.com/p/4092291107930631"

# ---- tweet 4: FinanceYF5 ----
GOOG_AISCI = "https://blog.google/innovation-and-ai/technology/ai/ai-science-research-december-2026"
UNITE = "https://www.unite.ai/google-led-study-reports-ai-time-savings-and-verification-bottlenecks/"
AIINSIDER = "https://aiinsiders.net/article/google-study-scientists-say-ai-saves-them-8-hours-a-week"

# ---- tweet 5: TigerTide1024 ----
CLS = "https://www.cls.cn/detail/2564587"
ITHOME = "https://www.ithome.com/1/043/506.htm"
INDIATODAY = ("https://www.indiatoday.in/technology/news/story/ai-workers-are-buying-guns-and-"
              "solar-panels-because-they-think-the-world-could-end-in-2027-3063075-2026-12-17")

# ---- tweet 6: leo114119 ----
NETEASE = "https://www.163.com/dy/article/LE2CP3VI055695CS.html"
DIGG = "https://digg.com/science/yj7xu45x"
KR36_2 = "http://www.36kr.com/p/4107446956181252"

CLAIMS = [
    # ================= tweet 1: 2132838114246738328 (CertiK) =================
    dict(tweet_id="2132838114246738328",
         claim="CertiK 发布了《Hack3D: 2026 报告》。",
         claim_type="entity", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": CERTIK_PAGE, "kind": "official",
                    "note": "CertiK 官网页面日期 December 15, 2026，标题 'CertiK Hack3D: 2026 Report'；正文称 2026-01-01 至 12-14 录得 850 起事件、96.2 亿美元毛损失；同一页提供 PDF 下载"},
                   {"url": CERTIK_PDF, "kind": "primary",
                    "note": "《CertiK_Hack3D_2026__Report_English.pdf》的下载链接（快照只抓到 PDF 原始字节流，正文未提取）"}],
         gold_note="CertiK 官方 2026-12-15 发布，属公司自有年度报告。"),

    dict(tweet_id="2132838114246738328",
         claim="2026 年是 Web3 安全史上损失最惨重的一年，损失达 96.2 亿美元。",
         claim_type="numeric", verdict="qualified", amplification=["condition_omission"],
         conditions=[{"text": "这是 CertiK 口径的毛损失（gross losses），统计窗口只到 2026-12-14（非 12 月 31 日全年），且包含事后被冻结或追回的 33 亿美元以上资金（报告归为 gross losses）；CertiK 是卖安全服务的厂商，口径/估算与其他追踪方不同（同页侧栏提到 Chainalysis 认为 2026 年加密盗窃达到创纪录的 100 亿美元）。按原样读『lost』会被理解为全年净损失。",
                      "match": ["毛损失", "gross", "截至 12 月 14", "12 月 14", "冻结", "追回", "口径", "估算", "全年", "vendor", "Chainalysis", "100 亿"]}],
         evidence=[{"url": CERTIK_PAGE, "kind": "official",
                    "note": "'Web3 security losses reached a record $9.62 billion across 850 incidents through December 14, 2026'；另写 'CertiK recorded 850 Web3 security incidents and $9,615,728,882 in gross losses from January 1 through December 14, 2026'，2025 全年 38.6 亿美元"},
                   {"url": CWD, "kind": "secondary",
                    "note": "独立报道：'CertiK counted $9,615,728,882 in gross losses across 850 incidents from 1 January to 14 December'；'Frozen or returned funds are included in gross losses'；'Totals may be revised and use CertiK's definitions and estimates, which differ from other trackers' cut-offs and counting rules'"}],
         gold_note="96.2 亿美元与『创纪录』在报告页面逐字对上（截至 2026-12-14，850 起）；但原推省略了『毛损失（含已冻结/追回）』『截至 12 月 14 日』与厂商自报口径，按原样读会误当全年净损失。"),

    dict(tweet_id="2132838114246738328",
         claim="2026 年的损失超过 2023、2024 和 2025 三年损失之和。",
         claim_type="comparison", verdict="unverifiable", amplification=[],
         conditions=[{"text": "本条快照里只能核对 2025 全年 38.6 亿美元（2026 年截至 12/14 为 96.2 亿）；官网页面与二手报道都没有给出 2023、2024 年的损失数字，报告 PDF 只抓到原始字节流、正文未提取，无法核对『超过三年之和』这个比较；且 2026 年数字只到 12 月 14 日。",
                      "match": ["2023", "2024", "2025", "三年", "38.6", "combined", "未提供", "PDF", "未提取", "无法核对"]}],
         evidence=[{"url": CERTIK_PAGE, "kind": "official",
                    "note": "页面只给 2026 年 96.2 亿与 2025 全年 38.6 亿（+149.3%）两个年度数字，未提 2023、2024"}],
         gold_note="『超过 2023+2024+2025 之和』需要 2023、2024 年数据，快照里没有；属无法证实，不是反驳。"),

    dict(tweet_id="2132838114246738328",
         claim="五起事件占 2026 年全部损失的 79.8%。",
         claim_type="numeric", verdict="unverifiable", amplification=[],
         conditions=[{"text": "快照页面没有出现『五起』或 79.8%：官网只写十起最大事件（不含钓鱼）占毛损失 85.1%，以及 Binance 一起约占总额三分之二（Q4 的 92.4%）；报告 PDF 正文未提取，无法核对 79.8%。",
                      "match": ["79.8", "五起", "Five", "85.1", "十起", "Binance", "三分之二", "PDF", "未提取", "无法核对"]}],
         evidence=[{"url": CERTIK_PAGE, "kind": "official",
                    "note": "'The ten largest incidents in CertiK's ranking, which excludes phishing, accounted for 85.1% of gross losses across all categories'；'The October 29 Binance incident accounted for approximately two-thirds of total losses'"},
                   {"url": CWD, "kind": "secondary",
                    "note": "同样只写十起最大事件（不含钓鱼）占 85.1%、Binance 约三分之二，未见五起 79.8%"}],
         gold_note="79.8% 在网页正文与二手报道中查无此数（网页可核对的是十起 85.1%、不含钓鱼）；PDF 未提取，无法验证。"),

    dict(tweet_id="2132838114246738328",
         claim="2026 年 Web3 安全事件 850 起，损失较 2025 年（38.6 亿美元、799 起）增长 149.3%。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": CERTIK_PAGE, "kind": "official",
                    "note": "'CertiK recorded 850 Web3 security incidents and $9,615,728,882 in gross losses from January 1 through December 14, 2026. Losses exceeded the full-year 2025 total of $3.86 billion by 149.3%. The number of incidents rose 6.4% from the 799 recorded in 2025.'"},
                   {"url": CWD, "kind": "secondary",
                    "note": "'up 149.3% from $3.86 billion across 799 incidents in 2025'"}],
         gold_note="850 起、799 起、2025 年 38.6 亿、+149.3% 均与报告页面逐字一致（2026 年窗口截至 12-14）。"),

    dict(tweet_id="2132838114246738328",
         claim="该报告还分析了损失趋势并给出如何防护的建议。",
         claim_type="general", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": CERTIK_PAGE, "kind": "official",
                    "note": "页面导语：'The report explores the trends behind the losses and how to stay protected'；并写报告考察攻击者如何利用交易签名系统、运营基础设施与第三方依赖，同时涉及钱包安全、地区威胁与资产追回"}],
         gold_note="与官网报告简介一致；建议包括核对收款地址/金额、限制热钱包余额等。"),

    # ================= tweet 2: 2132883413518672260 (LanceZPF1) =================
    dict(tweet_id="2132883413518672260",
         claim="「吃屁（Dust-eating）」指追热点、吸别人「汽车尾气」式的跟风行为。",
         claim_type="definition", verdict="supported", amplification=[], conditions=[],
         evidence=[],
         gold_note="作者自造的口语定义（追热点=吃别人尾气），按 SCHEMA §6.3 定义性陈述判 supported；无外部可核事实，evidence 为空。"),

    dict(tweet_id="2132883413518672260",
         claim="2026 年 AI 投资出现上半年 FOMO 狂热、下半年明显降温，世界模型等热点赛道资本撤离。",
         claim_type="general", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": YUNQI, "kind": "secondary",
                    "note": "云启资本管理合伙人 Yu Chen（2026-12-10）访谈：'In the first half there was unprecedented FOMO... In the second half... investment sentiment cooled, going straight from a hot summer to a cold winter'"},
                   {"url": QBIT, "kind": "secondary",
                    "note": "量子位 2026-11-08《资本正在撤离“世界模型”》：上半年热钱汹涌、下半年『一TS难求』，『不投世界模型了』，头部基金愿出手的项目已屈指可数；上半年部分机构出手过猛（某头部美元基金上半年已花光 2026 全年 AI 预算）"}],
         gold_note="两篇 2026 年 11–12 月的报道都支持『上半年 FOMO、下半年降温』与『世界模型资本撤离』；这是推文对行业背景的判断，核心事实有据。"),

    dict(tweet_id="2132883413518672260",
         claim="从煤炭、土木、金融、Web3 到世界模型，历史上追热点（从众）几乎总是错的。",
         claim_type="general", verdict="unverifiable", amplification=["unsourced", "absolute_overclaim"],
         conditions=[{"text": "『几乎总是』是覆盖多个行业的全称判断，推文没有给任何数据、样本或统计；快照里只有世界模型 2026 下半年降温一个例子（量子位），属单例，不能证明跨行业『总是』。",
                      "match": ["几乎总是", "数据", "统计", "样本", "证据", "没有", "例子", "单个", "世界模型"]}],
         evidence=[{"url": QBIT, "kind": "secondary",
                    "note": "只记录了世界模型 2026 年『上半年热、下半年降温』这一个赛道的单例，未提供跨行业统计"}],
         gold_note="跨行业『从众几乎总是错的』属无数据支撑的绝对化断言，判 unverifiable（不是反驳，是无法证实）。"),

    dict(tweet_id="2132883413518672260",
         claim="作者在 NeurIPS 期间与多位 VC、基础模型公司和高校 AP 交流后才形成上述判断。",
         claim_type="general", verdict="unverifiable", amplification=["unsourced"],
         conditions=[{"text": "私人行程与交谈没有可核记录；evidence_deep 里唯一的 NeurIPS 页面是 The Verge 2025-12-10 关于 NeurIPS 2025（San Diego）的报道，早于本条推文一年，未提及作者本人或这些交谈；无法核实作者是否到会、与谁交流。",
                      "match": ["NeurIPS", "VC", "AP", "交谈", "交流", "私人", "没有记录", "2025", "无法核实"]}],
         evidence=[{"url": VERGE, "kind": "secondary",
                    "note": "The Verge 2025-12-10 报道的是 NeurIPS 2025（San Diego）的见闻（RL mania、Google surging 等），不是 2026 年的 NeurIPS，也未涉及推文作者"}],
         gold_note="个人的会议交谈属无法核实自述；检索抓到的 NeurIPS 页面还是 2025 年的旧报道（时间对不上），不能作为本次交流的证据。"),

    dict(tweet_id="2132883413518672260",
         claim="AI 学术界不应被 FOMO 带偏去卷 LLM 主流赛道，应提前布局 2–3 年后的事。",
         claim_type="general", verdict="unverifiable", amplification=["unsourced"],
         conditions=[{"text": "这是价值判断与前瞻建议（『不应……不如……』），不是可核事实；其前提『LLM 主流赛道 2–3 年后会过时』也是预测，推文没有给数据或研究支撑。",
                      "match": ["不应", "建议", "判断", "预测", "2-3 年", "2–3 年", "FOMO", "没有", "数据", "证据"]}],
         evidence=[],
         gold_note="建议/预测类陈述，无一手数据可核，判 unverifiable（SCHEMA §6.3）。"),

    dict(tweet_id="2132883413518672260",
         claim="「一切都是短暂的，只有吃屁是永存的」——热点会退潮，而追热点的跟风行为永恒存在。",
         claim_type="general", verdict="unverifiable", amplification=["unsourced"],
         conditions=[{"text": "格言式主观概括，『永存』无法证伪，也没有任何出处或统计。",
                      "match": ["永存", "永恒", "格言", "主观", "没有出处", "无法证伪"]}],
         evidence=[],
         gold_note="修辞性总结，非可核事实。"),

    # ================= tweet 3: 2133062443819839576 (Evie_Build2026) =================
    dict(tweet_id="2133062443819839576",
         claim="11 月的 AI App 订阅收入榜中，情感陪伴类产品贡献了将近一半的收入。",
         claim_type="numeric", verdict="qualified", amplification=["condition_omission"],
         conditions=[{"text": "这一比例只在『11 月出海 AI 应用』的 39 款订阅收入榜口径下成立：14 款 AI 伴侣收入 3097.0 万美元，占 39 款总收入的 52.8%（已过半，而非『将近一半』）；加上 3 款角色生成产品共 3374 万美元、占 57.5%。若看全球 AI App 收入 Top 100（合计约 7.91 亿美元），伴侣类合计约 4494 万美元，只占约 5.7%；按产品数量算 14/39=35.9%（含角色生成 17/39=43.6%）。",
                      "match": ["出海", "39 款", "52.8%", "4494 万", "7.91 亿", "5.7%", "角色生成", "57.5%", "产品数", "Top 100", "口径", "将近一半"]}],
         evidence=[{"url": FF_1215, "kind": "primary",
                    "note": "非凡产研 2026-12-15：'14 款 AI 伴侣产品进入订阅收入榜，合计收入 3097.0 万美元，占 39 款入榜产品总收入的 52.8%。加上 3 款角色生成产品的 277.0 万美元，两类合计 3374.0 万美元，占全榜 57.5%'"},
                   {"url": FF_1207, "kind": "primary",
                    "note": "非凡产研 2026-12-07《2026 年 11 月全球 AI App 百强榜》进一步说明数据来自非凡产研 × 郎瀚威团队（AIWatch）联合发布，覆盖 Google Play 与 Apple App Store"}
                   ],
         gold_note="公众号把 39 款『出海 AI 应用』订阅收入榜的 52.8% 说成『将近一半』，且未说明这是出海榜而非全球榜（全球百强里伴侣类只占约 5.7%）；另按数量算也只是 35.9%（含角色生成 43.6%）。"),

    dict(tweet_id="2133062443819839576",
         claim="11 月榜单中，情感陪伴品类仍有新产品跑出来并进入收入榜前列（如 Whispy、Heyyyy 等）。",
         claim_type="general", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": FF_1215, "kind": "primary",
                    "note": "'Whispy 的下载量、App 月活和订阅收入分别增长 57.1%、48.1% 和 23.2%；Heyyyy 三项指标分别增长 42.3%、36.0% 和 22.9%；Crushie AI 也保持全项正增长'；'新面孔顶了上来'"},
                   {"url": FF_1207, "kind": "primary",
                    "note": "'Heyyyy 收入涨 22.9% 至 413 万美元，Emochi 涨 19.5%，Whispy 涨 23.2% 至 527 万美元创了新高，出海新面孔 SeaHaze 翻了两倍多（+232.1%）'"}],
         gold_note="『有新产品跑出来』与报道一致；报道同时强调这是品类内部『换血』（老头部 Tipsy/PolyBuzz 下滑），不是所有产品都在涨。"),

    dict(tweet_id="2133062443819839576",
         claim="情感陪伴这个品类持续地有新产品冒出、持续霸榜。",
         claim_type="general", verdict="qualified", amplification=["condition_omission"],
         conditions=[{"text": "11 月这个品类并非一路向上：AI 伴侣可比订阅收入合计下降 14.0%，25 款产品 App 月活合计下降 2.1%，头部 Tipsy 收入 -35.8%、PolyBuzz -41.9%、zeta -44.3%、Chai -56.2%；苹果 10–11 月下架多款伴侣应用并自 11-02 起要求陪伴应用标 18+（11-16 生效）；证据只有 2026 年 11 月单月榜单，不能证明跨月『持续霸榜』；Character.AI 10 月已申请破产。",
                      "match": ["下降", "14.0%", "14.2%", "35.8%", "41.9%", "下架", "苹果", "18+", "单月", "持续", "换血", "Character.AI"]}],
         evidence=[{"url": FF_1215, "kind": "primary",
                    "note": "'AI 伴侣可比订阅收入合计下降 14.0%，17 款产品的 App 下载量合计下降 8.6%，25 款产品的 App 月活合计下降 2.1%'；'Tipsy 仍以 1137.6 万美元排在收入榜第一，但收入环比跌了 35.8%'；'PolyBuzz... 订阅收入下降 41.9%'；苹果 10-16 审核新规、Talkie 11 月底下架"},
                   {"url": FF_1207, "kind": "primary",
                    "note": "'11 月榜单里伴侣类合计收入约 4494 万美元，环比跌去 14.2%'；'10 月 16 日，苹果改写了用户生成内容类应用的审核指南'；'11 月 2 日，苹果宣布含恋爱、陪伴功能的应用必须标注 18+，11 月 16 日生效'；'Character.AI，10 月已经申请了破产'"}],
         gold_note="『持续霸榜』忽略了 11 月伴侣类收入环比 -14.2%、多款头部下滑与苹果下架潮；只有单月数据，无法支持跨月持续。"),

    dict(tweet_id="2133062443819839576",
         claim="用户也持续为情绪价值买单。",
         claim_type="general", verdict="qualified", amplification=["condition_omission"],
         conditions=[{"text": "流水只统计应用商店内购（不含网页订阅、广告、硬件、企业服务、API），且 11 月伴侣类收入环比下降 14.2%——苹果下架/18+ 新规掐断了多款产品的 iOS 付费通道；头部单客变现很深（Whispy 每单位月活约 8.71 美元、Tipsy 约 4.09 美元）但靠少数重度付费用户支撑，波动大。『持续』在 11 月的口径下并不成立。",
                      "match": ["应用商店", "内购", "不含网页", "下降", "14.2%", "苹果", "下架", "18+", "重度付费", "波动", "持续"]}],
         evidence=[{"url": FF_1215, "kind": "primary",
                    "note": "'AI 伴侣可比订阅收入合计下降 14.0%'；'10 月 16 日，苹果更新了 App 审核规则...PolyBuzz、Tipsy、Zeta 都曾从 App Store 搜索结果中消失；Talkie 更直接，11 月底因涉性内容被苹果全球下架'"},
                   {"url": FF_1207, "kind": "primary",
                    "note": "'内购收入仅为应用商店监测口径，不包含网页端订阅、广告、硬件、企业服务、API 等收入'；'11 月榜单里伴侣类合计收入约 4494 万美元，环比跌去 14.2%'；'Whispy 高达 8.71 美元，Tipsy 4.09 美元...这个生意靠少数重度付费用户撑着'"}],
         gold_note="头部单客付费确实深、品类仍是最赚钱的出海品类；但 11 月收入环比下滑且受平台下架影响，『持续买单』需要限定口径与时点。"),

    dict(tweet_id="2133062443819839576",
         claim="该报告榜单来自 @FinanceYF5 团队。",
         claim_type="attribution", verdict="unverifiable", amplification=[],
         conditions=[{"text": "evidence_deep 抓到的两份报告都署名『非凡产研』，全球榜注明数据来自『非凡产研 × 郎瀚威团队（AIWatch）联合发布』，页面未出现 FinanceYF5；无法确认 @FinanceYF5 是否即非凡产研的 X 账号。",
                      "match": ["FinanceYF5", "非凡产研", "郎瀚威", "AIWatch", "署名", "未出现", "无法确认"]}],
         evidence=[{"url": FF_1215, "kind": "primary",
                    "note": "文末：'来源：非凡产研 · 腾讯新闻。'；'文章中的“非凡产研”是原始发布账号署名'"},
                   {"url": FF_1207, "kind": "primary",
                    "note": "'本文数据来自非凡产研 × 郎瀚威团队（AIWatch）联合发布的《2026 年 11 月全球 AI App 数据榜单》'，全文未出现 FinanceYF5"}],
         gold_note="报告的原始署名是『非凡产研』与郎瀚威团队（AIWatch），快照里没有把 @FinanceYF5 与它们对应起来的证据，故无法核实。"),

    dict(tweet_id="2133062443819839576",
         claim="榜单统计的是 2026 年 11 月的 AI App 订阅收入（App 应用商店内购口径）。",
         claim_type="date", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": FF_1207, "kind": "primary",
                    "note": "'数据来自非凡产研 × 郎瀚威团队（AIWatch）联合发布的《2026 年 11 月全球 AI App 数据榜单》，统计周期为 2026 年 11 月，覆盖 Google Play 与 Apple App Store'；'内购收入仅为应用商店监测口径'"},
                   {"url": FF_1215, "kind": "primary",
                    "note": "'39 款订阅收入榜产品合计收入 5863.2 万美元，环比下降 9.3%'；数据说明：App 端数据为非凡产研与郎瀚威团队（AIWatch）联合发布，覆盖 Google Play 与 Apple App Store，未统计国内安卓应用商店"}],
         gold_note="统计周期 2026 年 11 月、Google Play + App Store 内购；不含网页订阅/广告/硬件/API，也不含国内安卓商店。"),

    # ================= tweet 4: 2133077580785897499 (FinanceYF5) =================
    dict(tweet_id="2133077580785897499",
         claim="近三分之二的科学家表示，AI 让他们开始研究过去认为不可能或不现实的问题。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": GOOG_AISCI, "kind": "official",
                    "note": "Google 官方博客 2026-12-15：'two-thirds say they can now pursue questions they previously considered impractical or impossible'"},
                   {"url": AIINSIDER, "kind": "secondary",
                    "note": "'two-thirds say it lets them chase questions they once wrote off as impractical'，并指出这是问卷自报（'opinions, not measurements'）"},
                   {"url": UNITE, "kind": "secondary",
                    "note": "调查为两波：第一波 637 名美英科学家（2026 年 7–8 月），第二波 1,010 名来自 71 国（2026-10-28 至 12-07），合计 1,647 人"}],
         gold_note="官方原文即 two-thirds（≈2/3）；样本为超 1,600 名在职科学家的自报问卷（Google 自己的数据，未经独立复现），属核实者风险，写进 gold_note 即可。"),

    dict(tweet_id="2133077580785897499",
         claim="Google DeepMind 最新发布了一份 AI 科研报告。",
         claim_type="entity", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": GOOG_AISCI, "kind": "official",
                    "note": "博客日期 Dec 15, 2026：'Google, Google DeepMind, and MIT FutureTech analyzed ...'；'AI in Science: Early Insights, an empirical research paper from Google, Google DeepMind, and MIT FutureTech'"},
                   {"url": UNITE, "kind": "secondary",
                    "note": "'Google released the findings on December 15, 2026, in AI in Science: Early Insights, v2, an empirical paper produced with Google DeepMind and MIT FutureTech'"}],
         gold_note="2026-12-15 发布，由 Google、Google DeepMind 与 MIT FutureTech 联合完成（非 DeepMind 单独发布）；推文说『Google DeepMind 最新发布的报告』基本属实。"),

    dict(tweet_id="2133077580785897499",
         claim="该报告分析了 100 万次 Gemini 交互。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": GOOG_AISCI, "kind": "official",
                    "note": "'over 1 million de-identified Gemini (Gemini App, Google AI Mode, and Gemini API) science interactions'"},
                   {"url": UNITE, "kind": "secondary",
                    "note": "'1,025,266 de-identified Gemini science interactions'"}],
         gold_note="1,025,266 次（官方写 over 1 million），数字对得上。"),

    dict(tweet_id="2133077580785897499",
         claim="该报告分析了 18.5 万条 AI Agent 执行轨迹。",
         claim_type="numeric", verdict="qualified", amplification=["definition_stretch", "condition_omission"],
         conditions=[{"text": "官方口径是 185,000 个（unite 记 186,525 个）在 Google Antigravity 中运行的 agentic scientific workflows（智能体科研工作流），不是泛指的『AI Agent 执行轨迹』，范围仅限 Google Antigravity 的科研工作流。",
                      "match": ["185,000", "186,525", "Antigravity", "workflow", "工作流", "执行轨迹", "不是", "范围", "18.5 万"]}],
         evidence=[{"url": GOOG_AISCI, "kind": "official",
                    "note": "'185,000 Google Antigravity agentic scientific workflows'（博客正文）；并非 'execution traces'"},
                   {"url": UNITE, "kind": "secondary",
                    "note": "'186,525 Google Antigravity agent workflows'"}],
         gold_note="数量（18.5 万）对得上，但原文是 Google Antigravity 的『agentic workflows（智能体工作流）』，推文译成『AI Agent 执行轨迹』改变了统计对象，且限定了平台。"),

    dict(tweet_id="2133077580785897499",
         claim="该报告分析了 2.2 万种专业 AI 模型与工具。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": GOOG_AISCI, "kind": "official",
                    "note": "'over 22,000 specialized AI models and tools'（博客页头摘要）；正文写 '22,000 specialized AI tools for science'"},
                   {"url": UNITE, "kind": "secondary",
                    "note": "'an inventory of 22,778 specialized AI models and tools'"}],
         gold_note="『over 22,000』/22,778 对应推文的 2.2 万，口径含模型与工具；『种』是中文量词，不影响数字。"),

    dict(tweet_id="2133077580785897499",
         claim="该调查覆盖了 1600 名（以上）科学家。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": GOOG_AISCI, "kind": "official",
                    "note": "'surveyed more than 1,600 active scientists globally'"},
                   {"url": UNITE, "kind": "secondary",
                    "note": "'surveys of 1,647 active scientists'；两波：637（美英，2026 年 7–8 月）+ 1,010（71 国，2026-10-28 至 12-07）"},
                   {"url": AIINSIDER, "kind": "secondary",
                    "note": "'surveyed 1,600 scientists'；并指出 Google 未说明受访者招募方式"}],
         gold_note="官方写 more than 1,600，unite 给 1,647（637+1,010 两波）；数字属实。"),

    # ================= tweet 5: 2133080468325302604 (TigerTide1024) =================
    dict(tweet_id="2133080468325302604",
         claim="The Information 报道：「末日备灾」已经从硅谷富豪蔓延到 AI 公司内部（Anthropic、OpenAI 等员工的囤货行为）。",
         claim_type="general", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": ITHOME, "kind": "secondary",
                    "note": "IT之家 2026-12-17：'据《The Information》12 月 12 日报道'，硅谷上到超级富豪、下到普通企业员工都在为『AI 末日』做准备；并列出 Anthropic 员工等囤货细节"},
                   {"url": CLS, "kind": "secondary",
                    "note": "财联社 2026-12-17：'这种恐慌情绪已经从美国超级富豪以及阴谋论群体蔓延到了普通的科技业从业人员之中'"},
                   {"url": INDIATODAY, "kind": "secondary",
                    "note": "'According to a report by The Information, employees at top US AI firms like Anthropic and OpenAI are spending thousands of dollars on survival gear, weapons and emergency supplies'"}],
         gold_note="The Information 的原始报道日期为 12 月 12 日（IT之家转述），推文发于 12 月 16 日，说『刚爆』时间差 4 天，不算错。"),

    dict(tweet_id="2133080468325302604",
         claim="硅谷超级富豪（如奥尔特曼、扎克伯格）此前已在做末日准备。",
         claim_type="general", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": CLS, "kind": "secondary",
                    "note": "'OpenAI 首席执行官奥尔特曼...曾透露自己储备了黄金、抗生素、饮用水、电池、防毒面具、武器和其他应急物品'；'Meta首席执行官扎克伯格正在夏威夷考艾岛开发一个大型私人庄园...配备独立供电设备和食品储存空间的地下掩体'"},
                   {"url": ITHOME, "kind": "secondary",
                    "note": "同样记载扎克伯格考艾岛大型私人庄园（独立供电、食品储存空间及地下掩体）与奥尔特曼储备黄金、抗生素、饮用水、电池、防毒面具和武器"}],
         gold_note="『已经从富豪蔓延』的前提（富豪早有准备）有报道支持。"),

    dict(tweet_id="2133080468325302604",
         claim="一名 Anthropic 员工花费超过 1000 美元，在地下室囤积了食物、饮用水和医疗物资。",
         claim_type="numeric", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": CLS, "kind": "secondary",
                    "note": "'一名 Anthropic 的员工则花费超过 1000 美元在地下室囤积食物和饮用水，以及燃气灶、大容量便携式电池、口罩和医疗用品。该员工此前已拥有弓箭'"},
                   {"url": ITHOME, "kind": "secondary",
                    "note": "'一名 Anthropic 员工则花费超过 1,000 美元（现汇率约合 6,712 元人民币），在自家地下室储备食品、饮用水、卫生用品、丙烷炉具、便携式电源、口罩和医疗用品，还有弓箭'"},
                   {"url": INDIATODAY, "kind": "secondary",
                    "note": "'One Anthropic worker told The Information they spent over $1,000 on basement food and water, plus medical supplies, toilet paper, cat litter, a propane stove and a power station'"}],
         gold_note="1000 美元、食物/水/医疗物资三要素在财联社、IT之家与 India Today 三家一致。"),

    dict(tweet_id="2133080468325302604",
         claim="该员工的下一步采购清单里写的是太阳能电池板和离线 AI 模型。",
         claim_type="general", verdict="qualified", amplification=["condition_omission"],
         conditions=[{"text": "报道中的下一步采购清单除太阳能电池板和可在本地离线运行的 AI 模型外，还包括便携式星链（Starlink）卫星互联网设备和枪支（该员工此前已拥有弓箭）；推文只列前两项，读者会以为其准备主要围绕『断网断电』，漏掉了武装准备。",
                      "match": ["Starlink", "星链", "枪支", "gun", "弓箭", "bow", "清单", "还包括", "下一"]}],
         evidence=[{"url": CLS, "kind": "secondary",
                    "note": "'计划进一步购买便携式星链卫星互联网设备、枪支、太阳能电池板和一个离线人工智能模型'"},
                   {"url": ITHOME, "kind": "secondary",
                    "note": "'其后续采购计划还包括 Starlink 联网设备、枪支、太阳能电池板，以及能够在本地计算机上离线运行的 AI 模型'"},
                   {"url": INDIATODAY, "kind": "secondary",
                    "note": "'They also plan to buy guns, solar panels, a portable Starlink kit and an offline AI model'（'solar panels' 与 'offline AI model' 确实在清单里）"}],
         gold_note="太阳能电池板与离线 AI 模型确实出现在报道的采购清单中；但同一清单还有星链与枪支，推文选摘漏掉了最敏感的两项。"),

    dict(tweet_id="2133080468325302604",
         claim="造最前沿 AI 的人自己「都在」防断网断电。",
         claim_type="general", verdict="qualified", amplification=["absolute_overclaim", "anecdote_generalization"],
         conditions=[{"text": "证据只是《The Information》采访的若干匿名员工（一名 Anthropic 员工、一名前 OpenAI 研究员、其他 AI 安全从业者等），不代表『所有』造前沿 AI 的人；其准备动机包括 AI 失控、大规模失业、电网/互联网瘫痪与暴力风险等多种，不只是断网断电；报道同时提到并非所有从业者认同末日叙事（Dario Amodei 在 60 Minutes 上不同意）。",
                      "match": ["若干", "匿名", "个别", "并非所有", "动机", "失业", "失控", "断网断电", "Amodei", "60 Minutes", "都在", "以偏概全"]}],
         evidence=[{"url": CLS, "kind": "secondary",
                    "note": "报道称『越来越多』研究员参与枪械训练、留现金防电网和互联网瘫痪，属部分从业者现象"},
                   {"url": ITHOME, "kind": "secondary",
                    "note": "'硅谷一部分人担心 AI 失控...另一部分人则更担忧 AI 大规模替代人类工作岗位后...'；表述为『部分』而非全体"},
                   {"url": INDIATODAY, "kind": "secondary",
                    "note": "'Not everyone buys the doomsday fear. Still, not everyone thinks the apocalypse is near. On CBS 60 Minutes, Anthropic CEO Dario Amodei disagreed...'"}],
         gold_note="『都在』把若干匿名个案扩大为整个群体；报道明说『部分』，且列出多个不同动机与反对声音。"),

    dict(tweet_id="2133080468325302604",
         claim="（被引用的上一条推文称）用不到 2TB 的移动硬盘（实测约 1.6TB）就能装下核心百科、私人医生、大学课程和十几个本地 AI 模型，完全脱离云端运行。",
         claim_type="capability", verdict="unverifiable", amplification=["unsourced"],
         conditions=[{"text": "这是引用上一条推文（quoted.text）的说法；本条 evidence_deep 的三篇报道（财联社/IT之家/India Today）都没有关于 2TB、1.6TB、十几个本地 AI 模型或『实测』的任何信息，无法核对硬盘容量与能否『完全脱离云端运行』。",
                      "match": ["2TB", "1.6TB", "移动硬盘", "离线", "十几个", "本地 AI", "实测", "完全脱离", "证据", "无法核对"]}],
         evidence=[],
         gold_note="引用帖自述的离线部署能力，本条的证据快照未涉及；无法证实（非反驳）。"),

    # ================= tweet 6: 2133117428129534328 (leo114119) =================
    dict(tweet_id="2133117428129534328",
         claim="马斯克表示，2028 年底出现超级智能（ASI）的概率约为 100%。",
         claim_type="quote", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": DIGG, "kind": "secondary",
                    "note": "'Elon Musk put the probability of artificial superintelligence arriving by the end of 2028 at approximately 100% in a December 11, 2026, reply on X. His entire response: “The probability is ~100%.”'"},
                   {"url": NETEASE, "kind": "secondary",
                    "note": "2026-12-13 网易号《马斯克：2028年AI在认知任务上远超人类顶尖水平的概率是100%》：'马斯克回复，概率约为～100%'；并解释 ASI 定义（在大多数认知任务上超过人类顶尖水平）"}],
         gold_note="引语一致（约/～100%）。两处日期有出入（Digg 记 12 月 11 日回复；网易号文章记 12 月 12–13 日的两日回复），不影响『马斯克这么说』本身。"),

    dict(tweet_id="2133117428129534328",
         claim="Anthropic 刚发布报告测算：2028 年底 AI 在大多数认知任务上远超人类顶尖水平（ASI）的概率超过一半。",
         claim_type="numeric", verdict="qualified", amplification=["evidence_substitution", "condition_omission"],
         conditions=[{"text": "该说法来自 X 用户 @scaling01 2026-12-10 的帖子（'Anthropic research says there is a >50% chance of ASI by the end of 2028'）；Digg 明确说该论文未提供检视、身份/假设/数值未经核实，附图也未核验；Anthropic 官方未在快照中确认发布。另一篇网易号文章也只写『一位用户在 X 上援引 Anthropic 的报告称』。Digg 转述的 @deedydas 帖说，Anthropic 估计在『多数模拟（most simulations）』中 2028 年底可达到，含 RSI 假设与 4 项方法学不确定性。",
                      "match": ["scaling01", "帖子", "未提供", "未核实", "论文", "Anthropic", "most simulations", "模拟", "RSI", "不确定性", "报告", "援引"]}],
         evidence=[{"url": DIGG, "kind": "secondary",
                    "note": "'Musk was answering @scaling01, whose December 10 post claimed: “Anthropic research says there is a >50% chance of ASI by the end of 2028.”'；'The paper behind @scaling01's claim wasn't supplied for inspection, and the attached image wasn't inspected. That leaves the paper's identity, assumptions, numerical findings and relationship to Anthropic unverified here.'"},
                   {"url": NETEASE, "kind": "secondary",
                    "note": "'12月13日，一位用户在X上援引Anthropic的报告称，2028年底，人工智能在大多数认知任务上的能力（ASI）将远远超过人类顶尖水平，这一概率大于五成'"}],
         gold_note="『>50%』这层数字有社交帖与网易号转述，但来源是 X 帖子的二手援引，论文与报告身份未被核实；推文说『Anthropic 刚发报告』把未经核验的转述当成了已发布报告。"),

    dict(tweet_id="2133117428129534328",
         claim="该测算称 2028 年底 AI 会在绝大多数领域「全面碾压」人类顶尖专家。",
         claim_type="comparison", verdict="qualified", amplification=["condition_omission", "absolute_overclaim"],
         conditions=[{"text": "原文口径是『大多数认知任务（most cognitive tasks）』上的能力（ASI，Artificial Superintelligence），不是『绝大多数领域』，也不含物理操作等非认知任务；网易号列举的适用范围是编程、数学、生物学、医学、物理学、材料科学、芯片设计等认知工作；『全面碾压』是推文的绝对化转述。",
                      "match": ["认知任务", "most cognitive tasks", "大多数", "领域", "物理", "全面", "绝对", "ASI", "认知工作", "范围"]}],
         evidence=[{"url": NETEASE, "kind": "secondary",
                    "note": "'2028年底，人工智能在大多数认知任务上的能力（ASI）将远远超过人类顶尖水平...不仅包括编程和数学，也包括生物学、医学、物理学、材料科学、芯片设计等领域的认知工作'"},
                   {"url": DIGG, "kind": "secondary",
                    "note": "Digg 同页转述：ASI 的定义是 'better than the best humans at most cognitive tasks'；并非所有领域"}],
         gold_note="『大多数认知任务』被改成『绝大多数领域全面碾压』，范围与程度都被放大；且该判断本身依赖 RSI 模拟。"),

    dict(tweet_id="2133117428129534328",
         claim="马斯克的「约 100%」是对 @scaling01 转述 Anthropic 研究（ASI 概率 >50%）帖子的回复。",
         claim_type="entity", verdict="supported", amplification=[], conditions=[],
         evidence=[{"url": DIGG, "kind": "secondary",
                    "note": "'Musk was answering @scaling01, whose December 10 post claimed: “Anthropic research says there is a >50% chance of ASI by the end of 2028.”'"},
                   {"url": NETEASE, "kind": "secondary",
                    "note": "网易号：一位用户在 X 上援引 Anthropic 的报告称 2028 年底 ASI 概率大于五成，马斯克回复『概率约为～100%』"}],
         gold_note="回复对象与语境（转述 Anthropic 研究的帖子）两处来源一致。"),

    dict(tweet_id="2133117428129534328",
         claim="2025 年 10 月之后，Anthropic 自家模型的迭代速度直接翻倍。",
         claim_type="numeric", verdict="unverifiable", amplification=["evidence_substitution"],
         conditions=[{"text": "仅见于 X 用户 @deedydas 的帖子及其附图 1（Digg 转述）：'Oct 2025 shows an inflection point in model quality acceleration. We went from 15.3 AECI pts a year to ~33 pts per year [see pic 1]'（约 2.1 倍）；Digg 明确说所述论文未提供检视、附图未核验，Anthropic 官方未确认；AECI 是 Anthropic 在 Epoch ECI 基础上加入内部基准改出的内部指标，不是公开可复算的『迭代速度』。",
                      "match": ["deedydas", "图 1", "pic 1", "15.3", "33", "AECI", "未核验", "Epoch", "内部指标", "翻倍", "Oct 2025", "2025 年 10 月"]}],
         evidence=[{"url": DIGG, "kind": "secondary",
                    "note": "Digg 页引 @deedydas 帖：'Oct 2025 shows an inflection point in model quality acceleration. We went from 15.3 AECI pts a year to ~33 pts per year [see pic 1]'；该帖是社交平台帖，Digg 文中注明附图未核验、论文未提供"}],
         gold_note="『翻倍』对应 15.3→约 33 AECI 分/年（约 2.1 倍），但全部来自一张社交帖的附图 1，非 Anthropic 官方数据，无法核实。"),

    dict(tweet_id="2133117428129534328",
         claim="Anthropic 内部模型「已经飙到 Model 7」了。",
         claim_type="entity", verdict="unverifiable", amplification=["evidence_substitution"],
         conditions=[{"text": "仅见于 X 用户 @deedydas 的帖子（Digg 转述）：内部『Model 7』在 swarm 中 AECI 约 191，对比公开最强 Fable 5.2 约 180，AECI 10 分≈4 倍任务长度，并称『饱和 99% 内部基准、领先约 4 个月』；这些是匿名社交帖说法，所引论文与附图未经核验，Anthropic 未公开确认 Model 7 的存在与版本号。",
                      "match": ["Model 7", "deedydas", "AECI", "191", "180", "Fable", "内部基准", "未确认", "未核验", "帖子", "swarm"]}],
         evidence=[{"url": DIGG, "kind": "secondary",
                    "note": "Digg 页引 @deedydas 帖：'Anthropic's internal “Model 7” can handle tasks ~4x longer than the best public AI model today. It saturates 99% of internal benchmarks and is ~4mos ahead of the frontier.'；'The internal “Model 7” in a swarm has as an AECI of ~191'；Digg 注明该帖的论文与附图未经核验"}],
         gold_note="『Model 7』只出现在被转述的社交帖与附图中，无 Anthropic 官方或可检视报告佐证，判 unverifiable。"),
]
