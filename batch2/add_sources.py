#!/usr/bin/env python3
"""Add supplementary verified source pages into evidence_deep JSON files."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import retrieve_openweb as ro

def fetch_deep(url, limit=35000, timeout=25):
    for proxy in (False, True):
        cmd = ["curl", "-sL", "--compressed", "--max-time", str(timeout), "-A", ro.UA,
               "-w", "\n__STATUS__%{http_code}", url]
        if proxy:
            cmd[1:1] = ["-x", "http://127.0.0.1:7897"]
        out = subprocess.run(cmd, capture_output=True, timeout=timeout + 5)
        text = out.stdout.decode("utf-8", "ignore")
        m = re.search(r"__STATUS__(\d+)\s*$", text)
        code = int(m.group(1)) if m else 0
        body = text[:m.start()] if m else text
        if code == 200 and len(body) > 30:
            if url.endswith(".xml") or "export.arxiv.org" in url:
                return code, body[:limit]
            return code, ro.html_to_text(body)[:limit]
    return 0, ""

EXTRA = {
    "2133068352637608275": ["https://github.com/wasserth/TotalSegmentator"],
    "2133325043312791596": ["https://github.com/yisubox/gamge"],
    "2133124985657131279": ["https://github.com/hminhphi/kicad-pcb-workflow/blob/main/skills/pcb-current-check/SKILL.md"],
    "2133357758934401113": ["https://github.com/CodeWithCJ/SparkyFitness"],
    "2133226897068937526": [
        "https://theindependentai.com/hype-or-fact/end-of-harness-engineering-paper-claim",
        "http://export.arxiv.org/api/query?search_query=all:%22The+End+of+Harness+Engineering%22&max_results=10",
        "http://export.arxiv.org/api/query?id_list=2609.35738",
    ],
    "2133118065504329897": ["https://github.com/gyf2026/zhao-yang-mao"],
}

def main():
    for tid, urls in EXTRA.items():
        p = os.path.join(HERE, "evidence_deep", tid + ".json")
        d = json.load(open(p))
        have = {x.get("url") for x in d["pages"]}
        for u in urls:
            if u in have:
                continue
            st, txt = fetch_deep(u)
            d["pages"].append({"url": u, "status": st, "text": txt[:3000],
                               "deep_status": st, "deep_text": txt})
            print(tid, st, len(txt), u[:80], flush=True)
        json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
