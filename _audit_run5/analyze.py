#!/usr/bin/env python3
import csv, json, os, re, collections
from html.parser import HTMLParser

ROOT = r"C:\Users\Nathans first comput\knox"
OUT = os.path.join(ROOT, "_audit_run5")
rows = list(csv.DictReader(open(os.path.join(OUT, "audit.csv"), encoding="utf-8")))

print("rows", len(rows))
print("status counts", collections.Counter(r["status"] for r in rows))
print("schema combos", collections.Counter(r["schema"] for r in rows).most_common(10))
print("status_ok", collections.Counter(r["status_ok"] for r in rows))
print()
print("no meta pages:")
for r in rows:
    if not r["meta"]:
        print("  ", r["slug"], "| title:", r["title"][:80])
print()
print("title len: min", min(len(r["title"]) for r in rows), "max", max(len(r["title"]) for r in rows))
print("meta len: min", min(len(r["meta"]) for r in rows), "max", max(len(r["meta"]) for r in rows))
print("title dupes:", [t for t, c in collections.Counter(r["title"] for r in rows).items() if c > 1][:10])
print("h1 dupes:", [t for t, c in collections.Counter(r["h1"] for r in rows).items() if c > 1][:10])
print()
print("pages with >1 schema type:", [(r["slug"], r["schema"]) for r in rows if ";" in r["schema"]][:20])
print()
print("schema type counts:")
c = collections.Counter()
for r in rows:
    for t in r["schema"].split(";"):
        if t:
            c[t] += 1
print(c)
