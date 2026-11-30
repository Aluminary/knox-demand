#!/usr/bin/env python3
"""Canonicalize all stale Cloudflare hashes in knox/content/ to 3cae537a."""
import os, re, glob

BASE = "content"
NEW = "https://3cae537a.knox-demand.pages.dev"
STALE = ["4c4d54b7", "23a09cd3", "01fc8521", "a2d8cfc8", "5cd66aa1"]

files = glob.glob(os.path.join(BASE, "*.html")) + glob.glob(os.path.join(BASE, "glossary.html"))
# keyword-map.md sometimes carries hrefs too
files += glob.glob(os.path.join(BASE, "keyword-map.md"))

total = 0
for fp in files:
    with open(fp, encoding="utf-8") as f:
        s = f.read()
    orig = s
    for h in STALE:
        s = re.sub(r"https://" + h + r"\.knox-demand\.pages\.dev", NEW, s)
    if s != orig:
        with open(fp, "w", encoding="utf-8") as f:
            f.write(s)
        total += 1
        print("canonicalized:", os.path.basename(fp))

print(f"\nDone. Files canonicalized: {total}")
print(f"Remaining stale hashes:")
for h in STALE:
    c = 0
    for fp in files:
        with open(fp, encoding="utf-8") as f:
            c += f.read().count("https://" + h + ".knox-demand.pages.dev")
    if c:
        print(f"  {h}: {c}")
