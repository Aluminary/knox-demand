#!/usr/bin/env python3
import csv, collections, os, re

OUT = r"C:\Users\Nathans first comput\knox\_audit_run5"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit_full.csv"), encoding="utf-8")))

print("total", len(rows))
print("status", collections.Counter(r["status"] for r in rows))
print("schema combos", collections.Counter(r["schema"] for r in rows).most_common(10))
print("no meta", len([r for r in rows if not r["meta"]]))
print("no h1", len([r for r in rows if not r["h1"]]))
print("no schema", len([r for r in rows if not r["schema"]]))
print("no breadcrumb", len([r for r in rows if r["breadcrumb"] != "True"]))
print("bad json", sum(int(r["bad_json"]) for r in rows))
print("bad url pages", len([r for r in rows if int(r["bad_urls"]) > 0]))
print("stale yes", len([r for r in rows if r["stale"] == "yes"]))
print()
print("NO META:")
for r in rows:
    if not r["meta"]:
        print(f"  {r['slug']:45} title={r['title'][:70]!r} schema={r['schema']}")
print()
print("FAQPage-only:")
for r in rows:
    if "FAQPage" in r["schema"] and "Article" not in r["schema"]:
        print(f"  {r['slug']:45} schema={r['schema']} badurls={r['bad_urls']}")
print()
print("BAD URL PAGES:")
for r in rows:
    if int(r["bad_urls"]) > 0:
        print(f"  {r['slug']:45} bad={r['bad_urls']} schema={r['schema']}")
print()
# duplicate titles
titles = collections.defaultdict(list)
for r in rows:
    if r["title"]:
        titles[r["title"]].append(r["slug"])
dups = {t: s for t, s in titles.items() if len(s) > 1}
print("duplicate titles:", len(dups))
for t, s in list(dups.items())[:20]:
    print(f"  {t[:70]!r}\n     {s}")
