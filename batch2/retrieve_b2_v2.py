#!/usr/bin/env python3
"""BM25 retrieval for claims_batch2_v2.jsonl over corpus_batch2_v2.jsonl -> retrieval_v2/."""
from __future__ import annotations
import importlib.util, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("retrieve_v0", os.path.join(os.path.dirname(HERE), "retrieve.py"))
rv = importlib.util.module_from_spec(spec); spec.loader.exec_module(rv)


def main():
    rows = [json.loads(l) for l in open(os.path.join(HERE, "claims_batch2_v2.jsonl"), encoding="utf-8") if l.strip()]
    docs = [json.loads(l) for l in open(os.path.join(HERE, "corpus_batch2_v2.jsonl"), encoding="utf-8") if l.strip()]
    docs = [d for d in docs if len(d.get("text", "")) > 60]
    bm = rv.BM25(docs)
    outdir = os.path.join(HERE, "retrieval_v2")
    os.makedirs(outdir, exist_ok=True)
    for r in rows:
        ranked = bm.score(r["claim"])
        hits = []
        for s, i in ranked[:3]:
            if s <= 0:
                continue
            d = docs[i]
            hits.append({"doc_id": d["doc_id"], "url": d["url"], "score": round(s, 3),
                         "excerpt": rv.best_window(d["text"], r["claim"])})
        json.dump({"id": r["id"], "query": r["claim"][:140], "n_hits": len(hits), "hits": hits},
                  open(os.path.join(outdir, r["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"wrote {len(rows)} retrieval files")


if __name__ == "__main__":
    main()
