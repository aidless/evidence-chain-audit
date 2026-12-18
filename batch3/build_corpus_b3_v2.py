#!/usr/bin/env python3
"""Build batch2 corpus_batch3_v2.jsonl from evidence_deep pages.

Pool = union of evidence URLs cited by claims_batch3_v2.jsonl (same definition as
v0 build_corpus.py: every evidence URL recorded in the gold claims), text taken
from the already-fetched evidence_deep snapshots (no new network fetch).
"""
from __future__ import annotations
import glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "corpus_batch3_v2.jsonl")


def main():
    claims = [json.loads(l) for l in open(os.path.join(HERE, "claims_batch3_v2.jsonl"), encoding="utf-8") if l.strip()]
    pages = {}
    for f in sorted(glob.glob(os.path.join(HERE, "evidence_deep", "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        for p in d.get("pages", []):
            url = p.get("url")
            txt = p.get("deep_text") or p.get("text") or ""
            if url and txt and len(txt) > len(pages.get(url, "")):
                pages[url] = txt
    urls = []
    for c in claims:
        for e in c.get("evidence", []):
            u = e["url"]
            if u not in urls:
                urls.append(u)
    docs, miss = [], []
    for u in urls:
        t = pages.get(u)
        if not t:
            # tolerate trailing-slash / case / query-string mismatch
            base = lambda x: x.split("?")[0].split("#")[0].rstrip("/").lower()
            for pu, pt in pages.items():
                if base(pu) == base(u):
                    t = pt; break
        if not t:
            miss.append(u); continue
        docs.append({"doc_id": f"D{len(docs)+1:03d}", "url": u, "status": 200,
                     "chars": len(t), "text": t[:8000]})
    with open(OUT, "w", encoding="utf-8") as f:
        for d in docs:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
    print(f"corpus docs={len(docs)} from {len(urls)} evidence urls; missing text={len(miss)}")
    for m in miss:
        print("  missing:", m)


if __name__ == "__main__":
    main()
