#!/usr/bin/env python3
"""BM25 retrieval for batch2 claims (same BM25 as audit/retrieve.py)."""
from __future__ import annotations
import importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("retrieve_v0", os.path.join(AUDIT, "retrieve.py"))
rv = importlib.util.module_from_spec(spec); spec.loader.exec_module(rv)


def main():
    rows = [json.loads(l) for l in open(os.path.join(HERE, "claims_batch3_v2.jsonl"), encoding="utf-8") if l.strip()]
    docs = [json.loads(l) for l in open(os.path.join(HERE, "corpus_batch3_v2.jsonl"), encoding="utf-8") if l.strip()]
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
        rec = {"id": r["id"], "query": r["claim"][:140], "n_hits": len(hits), "hits": hits}
        json.dump(rec, open(os.path.join(outdir, r["id"] + ".json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
    n0 = sum(1 for r in rows if json.load(open(os.path.join(outdir, r["id"] + ".json")))["n_hits"] == 0)
    print(f"wrote {len(rows)} retrieval files; zero-hit claims={n0}")


if __name__ == "__main__":
    main()
