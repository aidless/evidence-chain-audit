#!/usr/bin/env python3
"""Retrieval step for the retrieval-augmented baseline.

Frozen v0 design: the source pool is corpus.jsonl (primary-source snapshots
built from every URL recorded in the audited claims; see build_corpus.py).
For each claim, run BM25 (ASCII words + CJK bigrams) over the corpus using the
claim text only, keep the top-3 documents (score > 0) and write a 1400-char
excerpt around the best-matching window to retrieval/<id>.json.

No network access, deterministic, reproducible.

Usage: python3 retrieve.py
"""
from __future__ import annotations
import json, math, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN_RE = re.compile(r"[a-z0-9_][a-z0-9_.\-]{1,}")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
STOP = set("the a an and or of to in on for with is are was were be by as at from that this it its".split())


def tokenize(s):
    s = s.lower()
    toks = [t for t in TOKEN_RE.findall(s) if t not in STOP]
    cjk = "".join(CJK_RE.findall(s))
    toks += [cjk[i:i + 2] for i in range(len(cjk) - 1)]
    return toks


class BM25:
    def __init__(self, docs, k1=1.5, b=0.75):
        self.docs = docs
        self.k1, self.b = k1, b
        self.toks = [tokenize(d["url"] + " " + d["text"]) for d in docs]
        self.tf = []
        for d in docs:
            c = collections.Counter(tokenize(d["text"]))
            for w in tokenize(d["url"]):
                c[w] += 6
            self.tf.append(c)
        self.dl = [len(t) for t in self.toks]
        self.avgdl = sum(self.dl) / max(1, len(self.dl))
        df = collections.Counter()
        for t in self.tf:
            df.update(t.keys())
        N = len(docs)
        self.idf = {w: math.log(1 + (N - c + 0.5) / (c + 0.5)) for w, c in df.items()}

    def score(self, q):
        qt = tokenize(q)
        # ASCII entity tokens are far more discriminative than CJK bigrams
        qt = qt + [w for w in qt if CJK_RE.match(w[0]) is None] * 4
        out = []
        for i, tf in enumerate(self.tf):
            s = 0.0
            for w in set(qt):
                wgt = qt.count(w)
                if w in tf:
                    f = tf[w]
                    s += wgt * self.idf.get(w, 0) * f * (self.k1 + 1) / (
                        f + self.k1 * (1 - self.b + self.b * self.dl[i] / self.avgdl))
            out.append((s, i))
        return sorted(out, reverse=True)


def best_window(text, q, width=1400):
    if len(text) <= width:
        return text
    qt = set(tokenize(q))
    cjk = [w for w in qt if len(w) == 2 and CJK_RE.match(w[0])]
    ascii_q = [w for w in qt if w not in cjk]
    tl = text.lower()
    best, bestpos = -1, 0
    step = 200
    for pos in range(0, len(text) - width + 1, step):
        win = tl[pos:pos + width]
        sc = sum(1 for w in ascii_q if w in win) + sum(1 for w in cjk if w in win)
        if sc > best:
            best, bestpos = sc, pos
    return text[bestpos:bestpos + width]


def main():
    rows = [json.loads(l) for l in open(os.path.join(HERE, "claims.jsonl")) if l.strip()]
    docs = [json.loads(l) for l in open(os.path.join(HERE, "corpus.jsonl")) if l.strip()]
    docs = [d for d in docs if len(d.get("text", "")) > 60]
    bm = BM25(docs)
    outdir = os.path.join(HERE, "retrieval")
    os.makedirs(outdir, exist_ok=True)
    for r in rows:
        ranked = bm.score(r["claim"])
        hits = []
        for s, i in ranked[:3]:
            if s <= 0:
                continue
            d = docs[i]
            hits.append({"doc_id": d["doc_id"], "url": d["url"], "score": round(s, 3),
                         "excerpt": best_window(d["text"], r["claim"])})
        rec = {"id": r["id"], "query": r["claim"][:140], "n_hits": len(hits), "hits": hits}
        json.dump(rec, open(os.path.join(outdir, r["id"] + ".json"), "w"),
                  ensure_ascii=False, indent=1)
    n0 = sum(1 for r in rows if json.load(open(os.path.join(outdir, r["id"] + ".json")))["n_hits"] == 0)
    print(f"wrote {len(rows)} retrieval files; zero-hit claims={n0}")


if __name__ == "__main__":
    main()
