# -*- coding: utf-8 -*-
"""Batch2 v2 additions: 15 finer-grained claims (13 qualified + 2 unsupported)
written from the SAME evidence_deep snapshots already fetched for v1; no new sources.

Rationale: v1 gold is 78/106 supported (73.6%) because the tweet set is mostly
factual. These additions surface conditions the v1 coarse claims swallowed
(implicit strong readings of the tweet wording) and two numeric/attribution
overstatements, so the four-class base rate is less lopsided.
"""

KH = "https://github.com/KKKKhazix/khazix-skills"
TS = "https://github.com/wasserth/TotalSegmentator"
GS = "https://github.com/OLDCIRCLE/GEO-SLEUTH"
TOK = "https://huggingface.co/blog/tokenizers-v1-release"
KICAD = "https://github.com/hminhphi/kicad-pcb-workflow"
CS193 = "https://cs193t.stanford.edu/"
INTACT = "http://zju3dv.github.io/INTACT-JEPA"
SF = "https://github.com/CodeWithCJ/SparkyFitness/blob/main/docs/src/faq.md"
AFS = "https://github.com/Azhi-ss/academic-figure-skills"
RLBOOK = "https://github.com/CHENHUNGCHUN/book-mathematical-foundation-of-reinforcement-learning"
SPRINGER = "https://link.springer.com/book/10.1007/978-981-97-3944-8"
MP = "https://github.com/mattpocock/skills?research=20261203"
LOyal = "http://loyal.ai/6gb"
ZYM = "https://github.com/gyf2026/zhao-yang-mao"
FACT = "https://theindependentai.com/hype-or-fact/end-of-harness-engineering-paper-claim"
AX = "http://export.arxiv.org/api/query?id_list=2609.35738"

CLAIMS = [
 # ---- 107 tweet 1 ----
 dict(tweet_id="2133404567878402058",
      claim="这 7 个 Skill 在 40 多个支持 Agent Skills 标准的 Agent 里装上就能直接用上全部能力（包括扫描磁盘、联网调研）。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "README 说明扫硬盘、联网调研、生成文件这些能力都需要 Agent 具备读写文件和上网权限，纯网页聊天框用不了——装上不等于能跑全部能力。",
                   "match": ["权限", "permission", "read", "write", "文件", "联网", "网络", "网页", "web", "聊天框", "chat"]}],
      evidence=[{"url": KH, "kind": "primary", "note": "README：40+ 支持该标准的 Agent 都能装；正文：「扫硬盘、联网调研、生成文件这些能力都需要 Agent 有读写文件和上网权限，纯网页聊天框用不了」"}],
      gold_note="「都能装」属实，但 README 明确标注了能力所需的文件/联网权限，纯网页聊天框用不了；把「能装」读成「装上即全能」会误导。"),
 # ---- 108 tweet 2 ----
 dict(tweet_id="2133068352637608275",
      claim="这套工具可以直接用于临床影像的轮廓勾画，替代放射科医生手工勾画。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "README 明说这不是医疗器械、不面向临床使用（not a medical device / not intended for clinical usage）；它只在被集成进已获批产品时作为组件出现，且需 Python>=3.10、PyTorch 等依赖，CPU 上要用 --fast 降分辨率。",
                   "match": ["medical device", "医疗器械", "clinical", "临床", "not intended", "不面向临床", "研究工具", "FDA", "依赖", "PyTorch", "fast"]}],
      evidence=[{"url": TS, "kind": "primary", "note": "README: 'This is not a medical device and is not intended for clinical usage. However, it is part of several FDA-approved products...'"}],
      gold_note="推文把它说成医学影像打工人能省掉勾轮廓的活；README 明确它不是医疗器械、不用于临床应用，临床链条里的使用只能作为获批系统组件。"),
 # ---- 109 tweet 3 ----
 dict(tweet_id="2133357003972149606",
      claim="geo-sleuth 对未见过的照片也能给出示例那样的定位结果（示例照就是它泛化精度的证据）。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "README 明说这两张示例照片此前都已被解出、教训已写进 skill，所以只是回归检查（regression checks），不代表未见照片上的准确率；「公开盲测集 + 端到端准确率」还在 Where it goes 的待办里。",
                   "match": ["regression", "回归", "blind", "盲测", "unseen", "未见", "已解出", "solved before", "accuracy", "精度"]}],
      evidence=[{"url": GS, "kind": "primary", "note": "README: 'Both photos had been solved before and lessons from them are in the skill, so these are regression checks, not accuracy on unseen photos.'；待办含 'A public blind-test set of unseen photos with an end-to-end accuracy number'"}],
      gold_note="定位能力属实，但示例是「已解过的回归样本」；推文把它当新照片也能复现的证据读会高估其未见精度。"),
 # ---- 110 tweet 4 ----
 dict(tweet_id="2133244815806804384",
      claim="tokenizers 1.0.0 的重写是完整的，可以直接替换 0.23 使用。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "官方博客：1.0.0 尚未暴露训练 API（does not expose a training API yet）；0.23 的部分功能未移植（windowing、token byte 等）；transformers 仍在使用 0.23；新旧编码输出相同率是 99.99% 而非 100%。",
                   "match": ["training API", "训练 API", "训练API", "训练接口", "not ported", "未移植", "transformers", "0.23", "99.99", "missing", "缺失"]}],
      evidence=[{"url": TOK, "kind": "primary", "note": "博客：'Improved training API: 1.0.0 does not expose a training API yet'；'Some features of 0.23 were not ported'；'same token ids in 99.99% of encodes'"}],
      gold_note="重写属实，但不是「完整无缺口的等价替换」：训练 API 缺失、部分 0.23 功能未移植、transformers 仍 pin 0.23。"),
 # ---- 111 tweet 4 ----
 dict(tweet_id="2133244815806804384",
      claim="50 倍加速意味着预处理从推理链路的瓶颈变成几乎感觉不到存在。",
      claim_type="causal", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "50× 是单线程编码吞吐对比 0.23 的 up-to（自家 tokbench）；官方博客明说 tokenizer 历史上通常不是 ML pipeline 的瓶颈，且未给出端到端推理/训练加速数字。",
                   "match": ["not historically the bottleneck", "historically", "历史上", "不是瓶颈", "通常不是", "up to", "up-to", "最高", "单线程", "single-thread", "端到端", "end-to-end", "自家"]}],
      evidence=[{"url": TOK, "kind": "primary", "note": "博客：'The tokenizer has not historically been the bottleneck within ML workflows...'；50× 为 single-thread encode throughput"}],
      gold_note="把局部编码吞吐的「最高 50×」直接外推成端到端预处理「几乎不耗时」；官方自己说 tokenizer 通常不是瓶颈。"),
 # ---- 112 tweet 5 ----
 dict(tweet_id="2133124985657131279",
      claim="给 Codex 或 Claude Code 配上对应的 Skill，就能完成 PCB 设计和检查（不需要再装别的工具）。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "README 的 Requirements：需要 KiCad（含 pcbnew Python）、KiCad MCP server（需 npm install && npm run build）、Node.js 18+、KiCad Python 里的 PyMuPDF/numpy；测试环境 KiCad 10.0.8 / Windows 11，KiCad 9 是服务器最低要求。",
                   "match": ["KiCad", "MCP", "Node", "npm", "pcbnew", "依赖", "要求", "Requirements", "工具链", "toolchain"]}],
      evidence=[{"url": KICAD, "kind": "primary", "note": "README Requirements: 'KiCad with its Python (pcbnew)... Node.js 18+... The KiCad MCP server: clone it, then run npm install && npm run build.'"}],
      gold_note="Skill 只是工作流提示层；设计/检查能力来自 KiCad + KiCad MCP server，另需 Node.js、PyMuPDF、numpy。"),
 # ---- 113 tweet 6 ----
 dict(tweet_id="2133371097915527538",
      claim="公众可以像斯坦福学生一样免费获得这门课的完整体验（录像、练习、助教支持与学分）。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "官网 Auditors 说明：录像在 YouTube 公开、作业材料在网站公开；但旁听者不能到场、也没有助教的答疑支持；非斯坦福人员要拿学分/成绩单需通过 Stanford Online 付学费。",
                   "match": ["助教", "TA", "support", "答疑", "学分", "credit", "tuition", "学费", "Stanford Online", "auditor", "旁听", "in person", "不能到场"]}],
      evidence=[{"url": CS193, "kind": "primary", "note": "官网 Auditors: 'All lecture videos are publicly available there, and all assignment materials are publicly available... auditors do not attend in person or receive support/advice from course staff'; credit-bearing via Stanford Online for a tuition fee"}],
      gold_note="「录像和练习免费」属实；但「同样免费向公众开放」若读成完整课程体验（助教、学分）就不成立。"),
 # ---- 114 tweet 8 ----
 dict(tweet_id="2133208073552691315",
      claim="INTACT-JEPA 用 1 轮训练就超过 LeWM 的 10 轮训练，训练效率高 10 倍（同条件对比）。",
      claim_type="comparison", verdict="qualified", amplification=["protocol_mismatch"],
      conditions=[{"text": "项目页注明：Published LeWM 保留自己的 10-epoch CEM 协议，只是 landscape context，不是 paired significance control；95.61% 是 4 任务 Direct（零候选）macro SR，平均 3 个模型 × 3 个 100-episode 种子。",
                   "match": ["CEM", "10-epoch", "10 epoch", "protocol", "协议", "paired", "landscape", "not a paired", "不同协议", "macro"]}],
      evidence=[{"url": INTACT, "kind": "primary", "note": "项目页：'Published LeWM retains its own 10-epoch CEM protocol and is landscape context rather than a paired significance control.'"}],
      gold_note="轮数 10→1 与成功率都可查到，但两者不是同协议对照，「效率高 10 倍」不成立。"),
 # ---- 115 tweet 11 ----
 dict(tweet_id="2133357758934401113",
      claim="AI 拍照认食物、靠聊天记饮食是开箱即用的能力（不必再自己配置模型服务）。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "FAQ：要启用 AI 聊天机器人需在 Web UI 里配置自己的 LLM 提供商凭据（configure your LLM provider credentials）；Garmin 同步要先在 docker-compose 启用集成；自托管数据/第三方 AI API 会按各自政策处理数据。",
                   "match": ["LLM", "API key", "API Key", "凭据", "credentials", "配置", "configure", "provider", "Ollama", "OpenAI", "docker-compose"]}],
      evidence=[{"url": SF, "kind": "primary", "note": "FAQ: 'You can enable the AI chatbot by configuring your LLM provider credentials in the Web UI under your account settings tab.'"}],
      gold_note="功能存在，但需要用户自带 LLM 凭据并配置；推文未给这个前提。"),
 # ---- 116 tweet 12 ----
 dict(tweet_id="2133340668517093387",
      claim="这套开源 Harness 能端到端自动产出论文配图（中途不需要用户选风格或做图片目检）。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "README：第一次出图有固定停点——未指定风格/参考图时先给 6 张预览等用户选完再画；缺信息会停下来问；其审核工具不能看图，不能代替实际图片目检（'它不能看图...不能代替实际图片目检'）。",
                   "match": ["停点", "预览", "选完", "用户", "风格", "不能看图", "目检", "inspect", "visual", "manual", "review", "human"]}],
      evidence=[{"url": AFS, "kind": "primary", "note": "README：第一次出图有一道固定停点（先看 6 张预览，等你选完再画）；'它不能看图，不能证明审核者的断言真实；FigureSpec 校验与记录校验都不能代替实际图片目检。'"}],
      gold_note="把「Harness」读成全自动流水线会漏掉 README 明写的风格选择停点与人工目检要求。"),
 # ---- 117 tweet 16 ----
 dict(tweet_id="2133370341946724484",
      claim="公开的《强化学习的数学基础》内容等同于正式出版版，读者无需购买即可得到全部正文。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "GitHub 公开的是书稿（fourth version of the book draft，2024-12，标注 'Minor update before printing'）与讲义/视频；正式出版版由 Springer 与清华大学出版社出版（© 2025），需购买/订阅（hardcover EUR 84.99、eBook EUR 71.68）；仓库未声明开源许可证。",
                   "match": ["draft", "书稿", "draft 版", "正式出版", "published", "Springer", "清华", "版权", "license", "许可证", "购买", "付费", "trial", "预售"]}],
      evidence=[{"url": RLBOOK, "kind": "primary", "note": "README: 'This is the fourth version of the book draft... final one before the book is officially published'"},
                {"url": SPRINGER, "kind": "official", "note": "Springer: Copyright Tsinghua University Press 2025；Hardcover ISBN 978-981-97-3943-1；需购买"}],
      gold_note="公开的是出版前书稿；把它读成与正式出版版等同（无需购买）会误导，且仓库没有开源许可证。"),
 # ---- 118 tweet 17 ----
 dict(tweet_id="2133130985181184223",
      claim="mattpocock/skills 只覆盖几个容易翻车的单点环节，不覆盖从需求、实现到评审的完整开发流程。",
      claim_type="general", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "README 的 skills 列表实际覆盖整条工程流程：grill-me/grill-with-docs（对齐）、triage（分派）、implement/implement-spec、wayfinder（大块工作规划）、tdd、diagnosing-bugs、domain-modeling、codebase-design、code-review 等；作者的卖点是「小而可组合、不接管流程」，不是「只覆盖几个环节」。",
                   "match": ["triage", "implement", "implement-spec", "wayfinder", "grill", "tdd", "code-review", "domain-modeling", "完整", "流程", "whole", "full", "compose", "组合"]}],
      evidence=[{"url": MP, "kind": "primary", "note": "README skills 列表：triage、implement、implement-spec、wayfinder、tdd、diagnosing-bugs、domain-modeling、codebase-design、code-review、grill-me 等；定位为 small, easy to adapt, and composable"}],
      gold_note="「不接管流程」是作者定位；但「只帮几个环节」与 README 的整条流程 skill 覆盖相矛盾，说小了能力边界。"),
 # ---- 119 tweet 22 ----
 dict(tweet_id="2133118065504329897",
      claim="「全丢给它自己去扫」意味着全流程无需人工介入（需要登录的站点也由它自动完成，扫码/验证码都不用你管）。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "README：需要登录的站点（X、LINUX DO）由你本人在浏览器里扫码或输验证码，它只在登录成功后留 cookie；且全程只读、不下单、不领券、不加购（'不会做的事：全程只读。不下单、不领券...'）。",
                   "match": ["只读", "不下单", "不领券", "登录", "扫码", "验证码", "cookie", "人工", "手动", "you must", "log in", "login", "read-only"]}],
      evidence=[{"url": ZYM, "kind": "primary", "note": "README：'需要登录的站点（X、LINUX DO）由你在浏览器窗口里自己扫码或输验证码，技能只在登录成功后留一份 cookie'；'全程只读。不下单、不领券、不加购、不发帖、不填任何表单'"}],
      gold_note="「自己去扫」不等于全自动无人值守；登录站点要人扫码，且只给链接结论、不替用户领券/下单。"),
 # ---- 120 tweet 19 ----
 dict(tweet_id="2133206385664086504",
      claim="压缩后 Loyal 6GB 的工具调用能力比 Qwen 3.8-27B 提升 11 分。",
      claim_type="numeric", verdict="unsupported", amplification=["evidence_substitution"],
      conditions=[{"text": "厂商自报数字里「+11」只属于 τ³-bench 任务完成（84.2 vs 72.8 = +11.4）；工具调用类基准的差是 BFCL v3 76.2 vs 71.2（+5.0）、BFCL v4 75.0 vs 70.8（+4.2），τ² 是 82.4 vs 80.6（+1.8）；且 Qwen/Bonsai 参考分来自 PrismML 白皮书，非第三方复现。",
                   "match": ["BFCL", "76.2", "71.2", "75.0", "70.8", "5.0", "4.2", "1.8", "τ²", "τ³", "tau2", "tau3", "84.2", "72.8", "自报", "self-report", "厂商"]}],
      evidence=[{"url": LOyal, "kind": "official", "note": "厂商基准表：BFCL v3 Tool calling 76.2 vs 71.2；BFCL v4 75.0 vs 70.8；τ² 82.4 vs 80.6；τ³ 84.2 vs 72.8（Loyal 6GB vs Qwen 3.8 27B）"}],
      gold_note="把 τ³ 任务完成的 +11.4 挪到「工具调用」上；按厂商自己的工具调用基准只提升约 4–5 分。"),
 # ---- 121 tweet 14 ----
 dict(tweet_id="2133226897068937526",
      claim="「手写 harness 作为一门手艺到头了」这一论断有同行评议论文的实验证据支持。",
      claim_type="general", verdict="unsupported", amplification=["absolute_overclaim"],
      conditions=[{"text": "事实核查页裁定为 Hype：没有同名论文；实际被引论文是 arXiv:2609.35738《Harness Learning Enables Generalizable Test-Time Adaptation》，它训练小 proposer 模型按执行反馈改写 solver 的 harness，研究的是自动化 harness 优化，不能支撑「手写 harness 终结」的论断。",
                   "match": ["2609.35738", "Harness Learning", "不存在", "no paper", "没有这篇", "标题", "Hype", "proposer", "harness learning", "自动化", "fact check"]}],
      evidence=[{"url": FACT, "kind": "secondary", "note": "'Hype. No paper has that title.'；被引论文为 Harness Learning Enables Generalizable Test-Time Adaptation (arXiv:2609.35738)"},
                {"url": AX, "kind": "primary", "note": "arXiv API 2609.35738 返回该论文，作者与摘要为 harness learning 主题"}],
      gold_note="推文的核心论断既无同名论文，也不被它可能指向的那篇论文的实验支持。"),
]
