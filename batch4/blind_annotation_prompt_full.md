# 任务：独立盲标 batch4 全量 132 条社媒子主张（第二标注者，分两半）

工作目录 = 会话工作区根（cwd）。所有路径用相对路径：`notes/xlinks-20261217/audit/batch4/...`
（如果必须用绝对路径：目录名 `F:\deepseek` 含一个字面反斜杠，bash 里写成 `"/home/liuzewen/F:\\deepseek/..."`。）

## 输入（只许读这三个 + 下面列的 evidence 文件）
- `notes/xlinks-20261217/audit/batch4/blind_sample_b4_full_part1.jsonl`（本半：65 条）或 `blind_sample_b4_full_part2.jsonl`（另一半：66 条），每行，每行 `{id, tweet_no, tweet_text, author, claim, claim_type, evidence_urls, evidence_file}`
- 每条推文的证据快照：`notes/xlinks-20261217/audit/batch4/evidence_deep/<tweet_id>.json`（注意：blind_sample 里 `evidence_file` 是 `evidence_deep/<tweet_id>.json`，tweet_id 可由 `evidence_file` 名取得）。
  结构：`{tweet_id, ..., pages:[{url, deep_status, deep_text, text, ...}]}`；`deep_text` 是抓取的网页正文（可能含导航栏噪声、可能截断）；`status` 200 才可信。
  页面文本检索用 python/grep 关键词查，不要把整页打印出来。

## 严禁
- 不得打开以下任何文件/目录（里面有我的 gold 标注与模型预测，看了就污染盲标）：
  `claims_batch2*.jsonl`、`claims_batch3*.jsonl`、`claims_batch4*.jsonl`、`gold/`、`results*/`、`runs*/`、`README.md`、`SUMMARY*`、`supplement*`、`metrics*`、`blind_annotation_b*.jsonl`、`blind_sample_b4.jsonl`、`AGREEMENT*`、`agreement*`。
- 不得编造 URL、数字；判断只以 evidence_deep 里的页面文本为依据；页面里没有的就说没有。

## 你要对每条 claim 做的判定
按「主张审计」判据：判断推文原文里的这条 claim，在给定证据下的成立程度。
- `supported`：按原样成立（一手证据支持，且没有会改变结论的关键遗漏）
- `qualified`：核心事实为真，但遗漏了重要条件/口径/协议/时间/范围，按原样读会误导
- `unsupported`：关键事实错误，或结论超出其自身证据
- `unverifiable`：没有一手来源、查无实据、无法证实
附加字段：
- `amplification`：可多选，只能取 `condition_omission, protocol_mismatch, attribution_mismatch, temporal_misrepresentation, absolute_overclaim, base_rate_neglect, evidence_substitution, definition_stretch, feasibility_omission, anecdote_generalization, unsourced`，可为空 `[]`。
- `omitted_conditions`：中文短句列表，列出该 claim 省略/掩盖的关键条件（verdict 非 supported 时至少写 1 条；无则 `[]`）。
- `evidence_urls`：你实际据以判断的 URL（只能来自该条 evidence 文件里的页面，禁止编造）。
- `reason`：1–2 句中文理由。
- `confidence`：0–1。

口径提示：
- 时点性数字（Star 数、榜单名次）以 2026-12-17 抓取快照为准：若与快照同量级/方向一致可判 supported 并写明抓取时点；榜单名次若快照里查不到就 unverifiable。
- 厂商自报数字（官方页/README）可以用来核实「它是否说了这个数字」，但若推文把它当第三方验证/普遍结论则是 qualified 或 unsupported。
- 观点、自述、主观质量评价（「效果不错」「非常实用」）→ unverifiable。
- 推文文本是 xhome 抓取的，可能在 t.co 处截断：截断断句本身判 unverifiable。
- 证据先说后写：你只看到 claim 文本与证据，不要臆测推文里没写的数字。

## 输出
把结果写到 `notes/xlinks-20261217/audit/batch4/blind_annotation_b_full_part1.jsonl`（65 行）或 `blind_annotation_b_full_part2.jsonl`（66 行），每行一个 JSON：
`{"id":"Gxxx","verdict":"...","amplification":[...],"omitted_conditions":[...],"evidence_urls":[...],"reason":"...","confidence":0.7}`
顺序与该半的 sample 一致。写完后用 python 校验行数、id 集合一致、verdict 都在四类里。
最后回复我：写入的文件路径 + 本半里你判了各类多少条 + 你对哪几条最没把握（id 列表）。
