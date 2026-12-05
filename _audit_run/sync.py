import os, glob, json, re, sys
from html.parser import HTMLParser

BASE = "content"
html_files = sorted(glob.glob(os.path.join(BASE, "**", "*.html"), recursive=True))
slugs = sorted(os.path.basename(f) for f in html_files)
print("local html files:", len(html_files))

d = json.load(open("_audit_run/si.json", encoding="utf-8"))
pages = d.get("pages", [])
si_slugs = [p.get("slug") for p in pages]
print("search-index entries:", len(pages))
print("unique si slugs:", len(set(si_slugs)))

local_set = set(slugs)
si_set = set(sl for sl in si_slugs if sl)
print("\nIn index but NOT on disk:", len(si_set - local_set))
for s in sorted(si_set - local_set)[:20]:
    print("   IDX-ONLY:", s)
print("\nOn disk but NOT in index:", len(local_set - si_set))
for s in sorted(local_set - si_set)[:20]:
    print("   DISK-ONLY:", s)