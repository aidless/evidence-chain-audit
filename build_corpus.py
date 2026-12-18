#!/usr/bin/env python3
"""Build the frozen primary-source corpus used by the retrieval baseline.

Pool = every unique evidence URL recorded in claims.jsonl (the URLs the
original deep-research pass verified as primary/official/secondary sources).
Each URL is fetched once; fetch status and a bounded plain-text snapshot are
stored in corpus.jsonl (frozen).  NOTE: this is an "oracle-ish" source pool,
not an open-web retriever - documented in README as a v0 limitation.

Usage: python3 build_corpus.py [--force]
"""
from __future__ import annotations
import argparse, concurrent.futures as cf, html, json, os, re, subprocess, time

HERE = os.path.dirname(os.path.abspath(__file__))
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120 Safari/537.36")
PROXY = "http://127.0.0.1:7897"


def curl(url, timeout=15, proxy=False):
    cmd = ["curl", "-sL", "--compressed", "--max-time", str(timeout),
           "-A", UA, "-w", "\n__STATUS__%{http_code}", url]
    if proxy:
        cmd[1:1] = ["-x", PROXY]
    try:
        out = subprocess.run(cmd, capture_output=True, timeout=timeout + 6)
        text = out.stdout.decode("utf-8", "ignore")
        m = re.search(r"__STATUS__(\d+)\s*$", text)
        code = int(m.group(1)) if m else 0
        body = text[:m.start()] if m else text
        return code, body
    except Exception:
        return 0, ""


def html_to_text(s):
    s = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def fetch_one(url):
    code, body = curl(url)
    if code != 200 or len(body) < 200:
        c2, b2 = curl(url, timeout=20, proxy=True)
        if c2 == 200 and len(b2) > len(body):
            code, body = c2, b2
    text = html_to_text(body)
    if len(text) < 100:
        # jina reader fallback for JS/Cloudflare pages
        c3, b3 = curl("https://r.jina.ai/" + url, timeout=25, proxy=True)
        if c3 == 200 and len(b3) > len(text):
            code, text = 200, html_to_text(b3)
    return {"url": url, "status": code, "chars": len(text), "text": text[:5000]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    out = os.path.join(HERE, "corpus.jsonl")
    if os.path.exists(out) and not args.force:
        print("corpus.jsonl exists; --force to rebuild")
        return
    rows = [json.loads(l) for l in open(os.path.join(HERE, "claims.jsonl")) if l.strip()]
    urls, seen = [], set()
    for r in rows:
        for e in r["evidence"]:
            u = e["url"]
            if u not in seen:
                seen.add(u)
                urls.append(u)
    print("unique urls:", len(urls), flush=True)
    docs = []
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(fetch_one, u): u for u in urls}
        for i, f in enumerate(cf.as_completed(futs), 1):
            d = f.result()
            docs.append(d)
            print(f"[{i}/{len(urls)}] {d['status']} {d['chars']} {d['url'][:90]}", flush=True)
    order = {u: i for i, u in enumerate(urls)}
    docs.sort(key=lambda d: order[d["url"]])
    with open(out, "w") as fh:
        for i, d in enumerate(docs):
            d["doc_id"] = f"D{i:03d}"
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    ok = sum(1 for d in docs if d["chars"] > 100)
    print(f"docs={len(docs)} usable={ok}")


if __name__ == "__main__":
    main()
