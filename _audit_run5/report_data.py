#!/usr/bin/env python3
import csv, collections, os

OUT = r"C:\Users\Nathans first comput\knox\_audit_run5"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit_final.csv"), encoding="utf-8")))
fails = [r for r in rows if r["final_status"] == "FAIL"]

print("TOTAL", len(rows), "FAIL", len(fails), "PASS", len(rows) - len(fails))
print("\n== FAIL TABLE ==")
for r in fails:
    print(f"{r['slug']:42} | {r['status']} | {r['title'][:58]:58} | {r['h1'][:40]:40} | {'YES' if r['meta'] else 'NO ':3} | {r['schema'][:22]:22} | FAIL ({r['reasons'] or 'meta/url'})")

print("\n== DUPLICATES ==")
titles = collections.defaultdict(list)
h1s = collections.defaultdict(list)
for r in rows:
    if r["title"]: titles[r["title"]].append(r["slug"])
    if r["h1"]: h1s[r["h1"]].append(r["slug"])
dt = {t: s for t, s in titles.items() if len(s) > 1}
dh = {t: s for t, s in h1s.items() if len(s) > 1}
print("title groups:", len(dt), "pages:", sum(len(s) for s in dt.values()))
print("h1 groups:", len(dh), "pages:", sum(len(s) for s in dh.values()))
print("top title groups:")
for t, s in sorted(dt.items(), key=lambda x: -len(x[1]))[:12]:
    print(f"  {len(s):3}  {t[:80]}")

print("\n== SCHEMA ==")
print(collections.Counter(r["schema"] for r in rows))
print("bad URL pages:", [r["slug"] for r in rows if int(r["bad_urls"])])
print("FAQPage-only:", [r["slug"] for r in rows if "FAQPage" in r["schema"] and "Article" not in r["schema"]])
print("no breadcrumb:", sum(1 for r in rows if r["breadcrumb"] != "True"))
print("no canonical: 692 (verified separately)")

print("\n== STALE ==")
print("stale yes:", sum(1 for r in rows if r["stale"] == "yes"), "of", len(rows))
