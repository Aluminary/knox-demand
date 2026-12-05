#!/usr/bin/env python3
"""Fix schema type breakdown + H1 sample + content depth."""
import json
import re
from collections import Counter
from html import unescape

rows = json.load(open("_audit_run/knox_audit_2026-12-05.json", encoding="utf-8"))


def ok(r):
    return not r["soft_404"] and bool(r["meta"]) and bool(r["h1"]) and r["ld_blocks"] > 0 and not r["broken_host"]


ok_rows = [r for r in rows if ok(r)]
print("OK pages:", len(ok_rows))
print("\nschema types among OK:")
print(Counter(r["schema"] for r in ok_rows))
print("\nschema types all pages:")
print(Counter(r["schema"] for r in rows))

print("\nH1 sample (first 5 OK):")
for r in ok_rows[:5]:
    print(f'  {r["page"]:<50} H1={r["h1"][:80]!r}')

print("\nH1 == title count:", sum(1 for r in ok_rows if r["h1"] == r["title"]))
print("H1 starts with title count:", sum(1 for r in ok_rows if r["h1"].startswith(r["title"][:40])))

# content depth: strip nav/scripts and count words from live bytes is not possible here;
# use local files for depth instead
import os
ROOT = "content"


def words(path):
    h = open(os.path.join(ROOT, path), encoding="utf-8", errors="replace").read()
    h = re.sub(r"<script.*?</script>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<[^>]+>", " ", h)
    return len(unescape(h).split())


ws = sorted((words(r["page"]), r["page"]) for r in ok_rows)
print("\nlocal word count (OK pages): min", ws[0][0], ws[0][1], "| median", ws[len(ws)//2][0], "| max", ws[-1][0])
print("under 300 words:", sum(1 for w, _ in ws if w < 300))
print("under 500 words:", sum(1 for w, _ in ws if w < 500))
print("smallest 10:")
for w, p in ws[:10]:
    print(f"  {w:>5}  {p}")