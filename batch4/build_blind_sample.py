#!/usr/bin/env python3
"""Build batch4 blind sample (all claims) + two halves + prompt files with correct counts."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    tweets = [json.loads(l) for l in open(os.path.join(HERE, "tweets.jsonl"), encoding="utf-8") if l.strip()]
    claims = [json.loads(l) for l in open(os.path.join(HERE, "claims_batch4.jsonl"), encoding="utf-8") if l.strip()]
    rows = []
    for c in claims:
        t = tweets[c["tweet_no"] - 1]
        ev = json.load(open(os.path.join(HERE, "evidence_deep", str(c["tweet_id"]) + ".json"), encoding="utf-8"))
        urls = [p["url"] for p in ev.get("pages", []) if p.get("deep_text")]
        rows.append({"id": c["id"], "tweet_no": c["tweet_no"], "tweet_text": t["text"],
                     "author": c["author"], "claim": c["claim"], "claim_type": c["claim_type"],
                     "evidence_urls": urls, "evidence_file": c["src"].split("batch4/")[-1]})
    n = len(rows)
    half = n // 2 + (n % 2)  # first half slightly larger
    with open(os.path.join(HERE, "blind_sample_b4_full.jsonl"), "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    for name, part in (("blind_sample_b4_full_part1.jsonl", rows[:half]),
                       ("blind_sample_b4_full_part2.jsonl", rows[half:])):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            for r in part:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("n", n, "part1", half, "part2", n - half)
    # prompt files: substitute counts in the generic prompt
    for fn in ("blind_annotation_prompt_full.md", "blind_annotation_prompt_full_part1.md", "blind_annotation_prompt_full_part2.md"):
        p = os.path.join(HERE, fn)
        t = open(p, encoding="utf-8").read()
        t = re.sub(r"全量 \d+ 条社媒子主张", f"全量 {n} 条社媒子主张", t)
        if "part1" in fn:
            t = re.sub(r"（本半：\d+ 条）", f"（本半：{half} 条）", t)
            t = re.sub(r"（\d+ 行）", f"（{half} 行）", t)
        if "part2" in fn:
            t = re.sub(r"（本半：\d+ 条）", f"（本半：{n - half} 条）", t)
            t = re.sub(r"（\d+ 行）", f"（{n - half} 行）", t)
        open(p, "w", encoding="utf-8").write(t)
    print("prompts updated")


if __name__ == "__main__":
    main()
