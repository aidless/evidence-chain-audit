#!/usr/bin/env python3
"""Refetch batch2 evidence pages with a larger text window (35k chars)."""
import json, glob, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import retrieve_openweb as ro

def fetch_deep(url, limit=35000, timeout=20):
    for proxy in (True, False):
        cmd = ["curl", "-sL", "--compressed", "--max-time", str(timeout), "-A", ro.UA,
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
                return code, ro.html_to_text(body)[:limit]
        except Exception:
            pass
    return 0, ""

import subprocess, re
outdir = os.path.join(HERE, "evidence_deep")
os.makedirs(outdir, exist_ok=True)
for f in sorted(glob.glob(os.path.join(HERE, "evidence", "*.json"))):
    d = json.load(open(f))
    op = os.path.join(outdir, os.path.basename(f))
    if os.path.exists(op):
        continue
    for p in d.get("pages", []):
        st, txt = fetch_deep(p.get("url", ""))
        p["deep_status"] = st
        p["deep_text"] = txt
    json.dump(d, open(op, "w"), ensure_ascii=False, indent=1)
    print(os.path.basename(f), sum(1 for p in d.get("pages", []) if p.get("deep_text")), flush=True)
