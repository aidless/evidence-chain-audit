# -*- coding: utf-8 -*-
"""Batch3 v2 gold: tweet 6 (aleph-tx, 2133107948809527737) revised 2026-12-18.

v1 judged all 6 claims unverifiable because the retrieval hit unrelated pages
(weslylaboy/sota, linux.do, v2ex). On 2026-12-18 the repository
github.com/AlephTX/aleph-tx was located (github search) and its repo page,
README/LICENSE/AGENTS.md and the full commit list (790 commits, via GitHub API)
were added to evidence_deep/2133107948809527737.json. These 6 claims replace
B3030-B3035 in claims_batch3_v2.jsonl; claim text / claim_type unchanged.
"""

REPO = "https://github.com/AlephTX/aleph-tx"
COMMITS = "https://github.com/AlephTX/aleph-tx/commits/main"
README = "https://raw.githubusercontent.com/AlephTX/aleph-tx/main/README.md"
LICENSE = "https://raw.githubusercontent.com/AlephTX/aleph-tx/main/LICENSE"
AGENTS = "https://raw.githubusercontent.com/AlephTX/aleph-tx/main/AGENTS.md"
API_COMMITS = "https://api.github.com/repos/AlephTX/aleph-tx/commits?per_page=100"

CLAIMS = [
    dict(tweet_id="2133107948809527737",
         claim="作者为优化 aleph-tx 牺牲了六个月的业余时间。",
         claim_type="numeric", verdict="unverifiable", amplification=["unsourced"],
         conditions=[{"text": "补抓确认仓库 AlephTX/aleph-tx 存在，提交记录为 2026-02-13 至 2026-12-17 共 790 次（作者 vimday 634 / Aleph (AI Agent) 155 / Neo 1），只能说明项目持续约 10 个月；「六个月」「业余时间」是作者自述，无工时/个人投入记录可核验。",
                      "match": ["六个月", "6 个月", "业余", "自述", "时间线", "提交", "无法验证", "aleph-tx"]}],
         evidence=[],
         gold_note="补抓（2026-12-18）：aleph-tx 仓库存在且提交跨 2026-02-13→2026-12-17（790 次）；但「六个月的业余时间」属自述，无法核验。"),

    dict(tweet_id="2133107948809527737",
         claim="作者一直在用 SOTA（state-of-the-art）模型不断优化 aleph-tx。",
         claim_type="capability", verdict="qualified", amplification=["condition_omission"],
         conditions=[{"text": "仓库有 AI 编码代理/AI 模型参与开发的痕迹（CLAUDE.md 指向 AGENTS.md、.claude/hooks/ 存在；提交作者含 Aleph (AI Agent) 155 次，集中在 2026-02–03；137 条提交信息含 Claude，分布在 2026-03/11/12），但推文未说明所用模型的具体型号与使用范围，「SOTA 模型」「一直」是作者自述的强度。",
                      "match": ["SOTA", "模型", "型号", "Claude", "Claude Code", "AI Agent", "自述", "未说明", "aleph-tx"]}],
         evidence=[{"url": REPO, "kind": "primary",
                    "note": "仓库含 CLAUDE.md（@AGENTS.md）、.claude/hooks/；README 定位为 perpetual markets 的执行与研究基础设施"},
                   {"url": AGENTS, "kind": "primary",
                    "note": "AGENTS.md：项目给编码代理（Claude Code / AGENTS 约定）的工作指引"},
                   {"url": API_COMMITS, "kind": "primary",
                    "note": "GitHub API 提交列表：790 次提交，作者 vimday 634 / Aleph (AI Agent) 155 / Neo 1；137 条提交信息含 Claude（2026-03:74、2026-11:59、2026-12:4）"}],
         gold_note="补抓后：仓库确有 AI agent/Claude 参与优化开发的记录（Aleph (AI Agent) 155 次提交；CLAUDE.md/.claude hooks；137 条提交信息含 Claude），核心事实有据；但未说明「SOTA」是哪个模型、AI 参与范围为部分提交，「一直」「不断」为自述，故判 qualified。"),

    dict(tweet_id="2133107948809527737",
         claim="前后花了几万美元的 token 费用。",
         claim_type="numeric", verdict="unverifiable", amplification=["unsourced"],
         conditions=[{"text": "补抓确认项目仓库存在且有 AI agent/Claude 参与开发，但 token 花费仍只有作者自述，无账单、用量或模型服务记录，「几万美元」无法核验。",
                      "match": ["几万美元", "数万美元", "token", "账单", "用量", "自述", "无法验证"]}],
         evidence=[],
         gold_note="自述花费，无账单/用量记录；补抓的仓库只有提交历史与代码，没有 token 费用说明，无法核验金额。"),

    dict(tweet_id="2133107948809527737",
         claim="作者与业内大佬不断交流来改进 aleph-tx。",
         claim_type="general", verdict="unverifiable", amplification=["unsourced"],
         conditions=[{"text": "推文未点名任何交流对象、会议或讨论记录，属无法核实的人脉自述；补抓的仓库页面中也没有相关记录。",
                      "match": ["业内", "大佬", "交流", "对象", "记录", "没有点名", "自述", "无法验证"]}],
         evidence=[],
         gold_note="无具体对象与记录，属主观自述，无法证实（补抓仓库后仍无记录）。"),

    dict(tweet_id="2133107948809527737",
         claim="aleph-tx 是作者的量化交易基础设施项目。",
         claim_type="entity", verdict="supported", amplification=[],
         conditions=[],
         evidence=[{"url": REPO, "kind": "primary",
                    "note": "仓库 About：'Perpetual futures trading software by AlphaWink: multi-venue order book capture, arrival-ordered replay and supervised execution in Rust and Go'；README：'execution and research infrastructure for perpetual markets'；MIT；76 stars（抓取日 2026-12-17）"},
                   {"url": README, "kind": "primary",
                    "note": "README：AlephTX — execution and research infrastructure for perpetual markets（Rust/Go 多场馆订单簿采集、回放与执行）"}],
         gold_note="补抓（2026-12-18）：AlephTX/aleph-tx 公开仓库存在，README 与 About 均定位为永续合约的执行/研究基础设施（量化交易）；项目归属来自推文自述（t.co 指向需登录的 X 文章，未抓到正文；仓库 owner vimday 的个人博客 alphawink.com 与组织 AlephTX 博客一致）。"),

    dict(tweet_id="2133107948809527737",
         claim="作者已把 aleph-tx 开源发布（欢迎借鉴交流）。",
         claim_type="general", verdict="supported", amplification=[],
         conditions=[],
         evidence=[{"url": REPO, "kind": "primary",
                    "note": "公开仓库 github.com/AlephTX/aleph-tx（MIT 许可，最近提交 2026-12-17，76 stars）"},
                   {"url": LICENSE, "kind": "primary",
                    "note": "LICENSE：MIT License，Copyright (c) 2026 AlephTX"}],
         gold_note="补抓（2026-12-18）：github.com/AlephTX/aleph-tx 公开可访问，LICENSE 为 MIT（Copyright (c) 2026 AlephTX），推文发布后仓库仍在更新（最近提交 2026-12-17）——「已开源」成立；归属同 B3034 说明。"),
]
