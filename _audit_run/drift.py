#!/usr/bin/env python3
"""Compare local repo pages vs live site to detect deploy drift."""
import json
import os
import re
from collections import Counter
from html import unescape

ROOT = "content"


def clean(s):
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", unescape(s)).strip()


def fields(path):
    html = open(path, encoding="utf-8", errors="replace").read()
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    title = clean(m.group(1)) if m else ""
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I)
    meta = unescape(m.group(1)).strip() if m else ""
    h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
                        html, re.S | re.I)
    types = []
    for b in blocks:
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict) and o.get("@type"):
                types.append(o["@type"])
        except Exception:
            pass
    return title, meta, len(h1s), ",".join(dict.fromkeys(types)) if types else "NONE"


local = {}
for f in os.listdir(ROOT):
    if f.endswith(".html"):
        local[f] = fields(os.path.join(ROOT, f))

print("local html:", len(local))
print("local missing meta:", sum(1 for v in local.values() if not v[1]))
print("local missing h1:", sum(1 for v in local.values() if not v[2]))
print("local no ld:", sum(1 for v in local.values() if v[3] == "NONE"))
tc = Counter(v[0] for v in local.values())
print("local unique titles:", len(tc), "of", len(local))
print("top local dupes:")
for t, n in tc.most_common(6):
    if n > 1:
        print(f"  {n:>3}x {t[:90]!r}")

# live rows
rows = json.load(open("_audit_run/final_5cd66aa1.json", encoding="utf-8"))
live = {r["page"]: r for r in rows}
print("\nlive pages:", len(rows))
print("live unique titles:", len(set(r["title"] for r in rows)))

# per-file comparison on a sample
diffs = 0
checked = 0
for f, (t, m, h, ld) in list(local.items()):
    if f not in live:
        continue
    r = live[f]
    checked += 1
    if r["title"] != t:
        diffs += 1
        if diffs <= 15:
            print(f"  DIFF {f}\n    local: {t[:80]}\n    live : {r['title'][:80]}")
print(f"\ncompared {checked} files, title diffs: {diffs}")