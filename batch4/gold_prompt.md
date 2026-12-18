# Task: batch4 gold drafting (one of 4 parallel parts)

Working directory = workspace root (cwd). All paths relative: `notes/xlinks-20261217/audit/batch4/...`.

## Inputs (read only)
- `notes/xlinks-20261217/audit/batch4/tweets.jsonl` — 22 tweets, line number = tweet_no 1..22 (you are assigned a range of tweets).
- `notes/xlinks-20261217/audit/batch4/evidence_deep/<tweet_id>.json` — evidence snapshot for each tweet: `pages: [{url, status, text, deep_status, deep_text}]`. `deep_text` is fetched page text (may contain noise, may be truncated). Use python/grep to search keywords; do NOT print whole pages.
- `notes/xlinks-20261217/audit/SCHEMA.md` — read §1 (fields), §2 (verdict rules), §3 (amplification types), §6 (v1 materiality gate / boundaries). Follow §6 strictly.

## What to produce
For EACH tweet in your range write 5–6 sub-claims into a Python file `notes/xlinks-20261217/audit/batch4/gold/part_<X>.py` with a module-level list `CLAIMS` of dicts:

```python
CLAIMS = [
    dict(tweet_id="...", claim="...", claim_type="entity|numeric|capability|general|...",
         verdict="supported|qualified|unsupported|unverifiable",
         amplification=["..."],              # SCHEMA §3 codes; [] if supported
         conditions=[{"text": "...", "match": ["关键词", "..."]}],   # qualified/unsupported 必须非空；supported 置 []
         evidence=[{"url": "https://...", "kind": "primary|official|secondary", "note": "..."}],  # 无证据可 []
         gold_note="..."),
]
```

Rules:
- `claim` must be a self-contained, checkable assertion in Chinese, faithful to the tweet text (can slightly normalise, no invented facts).
- Use only URLs that appear as a page in that tweet's `evidence_deep` file (do not invent URLs). Put the URL in `evidence` with a `note` quoting what the page actually says.
- Follow SCHEMA §6.1 materiality gate before choosing `qualified`: (1) omitting the condition changes whether the claim holds? (2) without it would a reader conclude wrongly? (3) is it a necessary precondition/protocol condition? If all three are "no" → `supported` (limitations go in `gold_note` only, `amplification=[]`, `conditions=[]`).
- SCHEMA §6.2: verifier ignorance ≠ omitted condition; method details ≠ omitted condition.
- SCHEMA §6.3: opinion/prediction/subjective evaluation → `unverifiable`; unsourced assertion → `unverifiable`; only factual error or conclusion exceeding evidence → `unsupported`.
- Time-point numbers (stars, rankings, counts) use the evidence snapshot as of 2026-12-17/18; if not in the snapshot, mark as appropriate.
- Vendor/self-reported numbers: can verify "it said this number"; if tweet treats it as third-party validation or universal conclusion → qualified/unsupported.
- `amplification` for qualified must include at least one code; `unsupported` should list what was overstated/missing in `conditions`.
- Use 简体中文 for text fields (claim, condition text, gold_note); URLs/keys in English fine.
- `tweet_id` must exactly equal the tweet's id in tweets.jsonl for that line.

## Validate before finishing
Run: `python3 -c "import importlib.util; s=importlib.util.spec_from_file_location('p','notes/xlinks-20261217/audit/batch4/gold/part_<X>.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); print(len(m.CLAIMS))"` and check that each entry has the required fields, verdict in the four classes, qualified entries have non-empty conditions, and every evidence URL exists among that tweet's evidence_deep pages.

Finally reply with: file path, number of claims per tweet, verdict distribution, and any tweet with thin evidence.
