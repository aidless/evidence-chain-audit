# -*- coding: utf-8 -*-
"""Batch2 v3 additions: 5 more non-supported claims (2 unsupported + 3 qualified),
all from existing evidence_deep pages. Only 2 new *unsupported* claims were
defensible without duplicating an existing gold claim; see README v3 note."""

INTACT = "http://zju3dv.github.io/INTACT-JEPA"
TS = "https://github.com/wasserth/TotalSegmentator"
TOK = "https://huggingface.co/blog/tokenizers-v1-release"
FACT = "https://theindependentai.com/hype-or-fact/end-of-harness-engineering-paper-claim"
LOyal = "http://loyal.ai/6gb"

CLAIMS = [
 dict(tweet_id="2133226897068937526",
      claim="推文所引论文的作者是一群中国研究者（作者归属为中国研究者团队）。",
      claim_type="attribution", verdict="unsupported", amplification=["attribution_mismatch"],
      conditions=[{"text": "没有标题为 the end of harness engineering 的论文，该「论文」不存在，故其作者归属无从成立；arXiv 检索只命中无关的 2607.14707，事实核查页称该帖为 Hype；实际被引论文是 arXiv:2609.35738《Harness Learning Enables Generalizable Test-Time Adaptation》。",
                   "match": ["2609.35738", "不存在", "no such paper", "没有这篇", "标题", "Hype", "Harness Learning", "fact check", "查无"]}],
      evidence=[{"url": FACT, "kind": "secondary", "note": "'Hype. No paper has that title.'；被引论文为 Harness Learning Enables Generalizable Test-Time Adaptation (arXiv:2609.35738)"}],
      gold_note="「一群中国研究者发表」预设了一篇同名论文存在；事实核查与 arXiv 检索均否认该标题存在。"),
 dict(tweet_id="2133206385664086504",
      claim="压缩后「工具调用」和「任务完成」两项评测都各自提升 11 分。",
      claim_type="numeric", verdict="unsupported", amplification=["evidence_substitution"],
      conditions=[{"text": "厂商自报表里只有 τ³-bench 任务完成是 84.2 vs 72.8（+11.4）；工具调用类 BFCL v3 76.2 vs 71.2（+5.0）、BFCL v4 75.0 vs 70.8（+4.2），τ² 82.4 vs 80.6（+1.8）；Qwen 参考分取自 PrismML 白皮书而非同次实测。",
                   "match": ["BFCL", "76.2", "71.2", "75.0", "70.8", "5.0", "4.2", "1.8", "τ²", "τ³", "84.2", "72.8", "自报", "self-report", "厂商"]}],
      evidence=[{"url": LOyal, "kind": "official", "note": "厂商基准表：BFCL v3 76.2/71.2、BFCL v4 75.0/70.8、τ² 82.4/80.6、τ³ 84.2/72.8（Loyal 6GB vs Qwen 3.8 27B）"}],
      gold_note="「两项都涨 11 分」不成立：+11 只属 τ³ 任务完成；工具调用只有约 +4~5 分。"),
 dict(tweet_id="2133208073552691315",
      claim="INTACT-JEPA 的 95.61% 平均任务成功率代表其通用机器人任务能力（包括真实机器人操作）。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "项目页 95.61% 是 4 个任务（PushT、Cube、Reacher、TwoRoom）的 Direct 零搜索 macro SR（3 个模型 × 3 个 100-episode 种子）；页面未展示真实机器人实验，也未说明任务分布外的泛化。",
                   "match": ["4", "四个", "PushT", "Cube", "Reacher", "TwoRoom", "仿真", "simulat", "真实机器人", "real robot", "Direct", "zero-search", "macro"]}],
      evidence=[{"url": INTACT, "kind": "primary", "note": "项目页：'Task-specific INTACT is trained end to end for one full-data epoch... Macro 95.61'；表格列为 PushT/Cube/Reacher/TwoRoom"}],
      gold_note="95.61% 的适用范围只有 4 个实验任务、且是 Direct 模式；把它读成通用（含真机）机器人能力会越出证据。"),
 dict(tweet_id="2133068352637608275",
      claim="TotalSegmentator 可以从任意（any）CT 或 MRI 影像里稳定分出解剖结构。",
      claim_type="capability", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "README 的定位是 'most major anatomical structures in any CT or MR image' 但同段写 'works well on most images'（不是全部）；训练分布有限，且 README 明说不是医疗器械、不面向临床；需 Python>=3.10、PyTorch 等依赖。",
                   "match": ["most", "大多数", "不是全部", "works well on most", "训练分布", "clinical", "临床", "medical device", "依赖", "PyTorch"]}],
      evidence=[{"url": TS, "kind": "primary", "note": "README: 'Tool for segmentation of most major anatomical structures in any CT or MR image... works well on most images.'；'This is not a medical device and is not intended for clinical usage.'"}],
      gold_note="「任意影像」被官方原文的 most 限定：多数影像可用、非全部；也非医疗器械。"),
 dict(tweet_id="2133244815806804384",
      claim="50 倍加速适用于所有平台、所有输入与所有使用方式。",
      claim_type="numeric", verdict="qualified", amplification=["condition_omission"],
      conditions=[{"text": "官方口径是单线程「编码」吞吐相对 0.23 的最高（up to）50×，来自自家 tokbench（AMD EPYC 7R13 单核）的测量；未承诺多线程、训练或任意输入都达 50×，且 1.0.0 尚无训练 API。",
                   "match": ["up to", "最高", "单线程", "single-thread", "0.23", "EPYC", "自家", "benchmark", "encode", "编码", "训练", "training"]}],
      evidence=[{"url": TOK, "kind": "primary", "note": "博客：'up to 50× faster than 0.23'；Figure 1/3 为 single-thread encode throughput；'1.0.0 does not expose a training API yet'"}],
      gold_note="50× 是单线程编码吞吐的上限口径，不是跨平台/跨用法的普遍保证。"),
]
