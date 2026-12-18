#!/usr/bin/env python3
"""Open-web retrieval for the "openweb" retrieval-arm variant (B).

Uses the locally installed dsh-free-search stdio MCP server
(profiles/web/node_modules/dsh-free-search/bin/mcp.js) with the Exa engine:
  1) web_search(claim)            -> up to 6 results (title/url/snippet)
  2) web_fetch(top-2 URLs)        -> page text, 20000 chars, HTML stripped
Writes retrieval_openweb/<id>.json (frozen once written).

Run: python3 retrieve_openweb.py [--shards 3] [--limit N]
"""
from __future__ import annotations
import argparse, html, json, multiprocessing as mp, os, re, subprocess, time, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "retrieval_openweb")
MCP = os.path.expanduser("~/.dsh/profiles/web/node_modules/dsh-free-search/bin/mcp.js")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"


def html_to_text(s):
    s = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()



def fetch_page(url, timeout=12):
    """Plain curl fetch (direct then local proxy); returns (status, text)."""
    for proxy in (False, True):
        cmd = ["curl", "-sL", "--compressed", "--max-time", str(timeout), "-A", UA,
               "-w", "\n__STATUS__%{http_code}", url]
        if proxy:
            cmd[1:1] = ["-x", "http://127.0.0.1:7897"]
        try:
            out = subprocess.run(cmd, capture_output=True, timeout=timeout + 5)
            text = out.stdout.decode("utf-8", "ignore")
            m = re.search(r"__STATUS__(\d+)\s*$", text)
            code = int(m.group(1)) if m else 0
            body = text[:m.start()] if m else text
            if code == 200 and len(body) > 300:
                return code, html_to_text(body)[:3000]
        except Exception:
            pass
    return 0, ""


class Client:
    def __init__(self, engine="exa"):
        env = dict(os.environ)
        env.update({"MCP_SEARCH_ENGINE": engine, "MCP_MAX_RESULTS": "6", "MCP_LANG": "zh"})
        self.p = subprocess.Popen(["node", MCP], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, text=True, bufsize=1, env=env)
        self.id = 0
        self.request("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                                    "clientInfo": {"name": "audit-openweb", "version": "0"}})
        self.notify("notifications/initialized")

    def notify(self, method, params=None):
        msg = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            msg["params"] = params
        self.p.stdin.write(json.dumps(msg) + "\n"); self.p.stdin.flush()

    def request(self, method, params):
        self.id += 1
        mid = self.id
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": mid, "method": method,
                                       "params": params}) + "\n")
        self.p.stdin.flush()
        while True:
            line = self.p.stdout.readline()
            if not line:
                raise RuntimeError("mcp eof")
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("id") == mid:
                return r

    def call(self, name, args):
        r = self.request("tools/call", {"name": name, "arguments": args})
        res = r.get("result") or {}
        text = ""
        for c in res.get("content", []):
            if c.get("type") == "text":
                text += c.get("text", "")
        return text, bool(res.get("isError"))

    def close(self):
        try:
            self.p.terminate()
        except Exception:
            pass


def parse_results(text):
    out = []
    for line in text.splitlines():
        m = re.match(r"^\s*-\s*\[(.+?)\]\((https?://[^\s)]+)\)\s*(?:\([^)]*\))?\s*(?:—\s*(.*))?$", line)
        if m:
            out.append({"title": m.group(1)[:200], "url": m.group(2),
                        "snippet": (m.group(3) or "")[:500]})
    return out


def worker(shard_id, shard, outdir, engine="exa", retry_errors=False):
    cl = Client(engine)
    for i, c in enumerate(shard):
        path = os.path.join(outdir, c["id"] + ".json")
        if os.path.exists(path):
            if not retry_errors:
                continue
            try:
                old = json.load(open(path))
                if not old.get("error") and old.get("results"):
                    continue
            except Exception:
                pass
        rec = {"id": c["id"], "query": c["claim"][:200], "engine": engine,
               "retrieved_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "error": None,
               "results": [], "pages": []}
        try:
            text, err = cl.call("web_search", {"query": c["claim"][:200], "max_results": 6,
                                               "engine": engine})
            if err:
                rec["error"] = text[:200]
            else:
                rec["results"] = parse_results(text)
            for r in rec["results"][:2]:
                st, ptxt = fetch_page(r["url"])
                rec["pages"].append({"url": r["url"], "status": st, "text": ptxt})
        except Exception as e:  # noqa
            rec["error"] = str(e)[:300]
        json.dump(rec, open(path, "w"), ensure_ascii=False, indent=1)
        ok = sum(1 for p in rec["pages"] if p["status"] == 200 and p["text"])
        print(f"[s{shard_id} {i+1}/{len(shard)}] {c['id']} results={len(rec['results'])} pages={ok} err={rec['error']}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shards", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--engine", default="exa")
    ap.add_argument("--retry-errors", action="store_true")
    ap.add_argument("--claims", default="claims.jsonl")
    ap.add_argument("--out-dir", default="retrieval_openweb")
    args = ap.parse_args()
    outdir = os.path.join(HERE, args.out_dir) if not os.path.isabs(args.out_dir) else args.out_dir
    os.makedirs(outdir, exist_ok=True)
    rows = [json.loads(l) for l in open(os.path.join(HERE, args.claims)) if l.strip()]
    if args.limit:
        rows = rows[:args.limit]
    shards = [rows[i::args.shards] for i in range(args.shards)]
    procs = []
    for i, s in enumerate(shards):
        p = mp.Process(target=worker, args=(i, s, outdir, args.engine, args.retry_errors))
        p.start(); procs.append(p)
    # single-process fallback if fork unsupported
    for p in procs:
        p.join()
        if p.exitcode not in (0, None):
            print("shard exit", p.exitcode)


if __name__ == "__main__":
    main()
