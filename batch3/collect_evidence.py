#!/usr/bin/env python3
"""Batch-2 evidence collector: for each selected tweet, search the open web
via dsh-free-search stdio MCP (engine fallback parallel→exa) and fetch the
top-3 result pages with curl. Writes batch2/evidence/<tweet_id>.json."""
from __future__ import annotations
import json, multiprocessing as mp, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import retrieve_openweb as ro  # noqa: E402


def worker(shard_id, tweets, outdir):
    cl = ro.Client("parallel")
    for i, t in enumerate(tweets):
        path = os.path.join(outdir, t["id"] + ".json")
        if os.path.exists(path):
            continue
        q = t["text"].replace("\n", " ")[:220]
        rec = {"tweet_id": t["id"], "screen": t["screen"], "query": q,
               "engine": "parallel", "retrieved_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
               "error": None, "results": [], "pages": []}
        try:
            text, err = cl.call("web_search", {"query": q, "max_results": 6, "engine": "parallel"})
            if err:
                rec["error"] = text[:200]
            else:
                rec["results"] = ro.parse_results(text)
            for r in rec["results"][:3]:
                try:
                    st, ptxt = ro.fetch_page(r["url"])
                    rec["pages"].append({"url": r["url"], "status": st, "text": ptxt})
                except Exception:
                    rec["pages"].append({"url": r["url"], "status": 0, "text": ""})
        except Exception as e:  # noqa
            rec["error"] = str(e)[:300]
        json.dump(rec, open(path, "w"), ensure_ascii=False, indent=1)
        ok = sum(1 for p in rec["pages"] if p["status"] == 200 and p["text"])
        print(f"[s{shard_id} {i+1}/{len(tweets)}] {t['id']} results={len(rec['results'])} pages={ok} err={rec['error']}", flush=True)


def main():
    outdir = os.path.join(HERE, "evidence")
    os.makedirs(outdir, exist_ok=True)
    tweets = [json.loads(l) for l in open(os.path.join(HERE, "tweets.jsonl")) if l.strip()]
    shards = [tweets[i::2] for i in range(2)]
    procs = []
    for i, s in enumerate(shards):
        p = mp.Process(target=worker, args=(i, s, outdir))
        p.start(); procs.append(p)
    for p in procs:
        p.join()


if __name__ == "__main__":
    main()
