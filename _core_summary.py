import csv, json
from collections import Counter

rows = list(csv.DictReader(open("_audit_work/live_pages.csv", encoding="utf-8")))
print("live rows:", len(rows))

print("\n=== core pages (page01-21) live ===")
for r in rows:
    p = r["Page"]
    if p.startswith("page") and any(p.startswith(f"page{i:02d}-") for i in range(1, 22)):
        print(f"{p:45s} | {r['HTTP']} | {r['Status']:8s} | {r['Words']:>4}w | {r['Schema'][:40]:40s} | {r['Issues']}")

print("\n=== page06 / page08 ===")
for r in rows:
    if r["Page"] in ("page06-electrical.html", "page08-electrical.html"):
        print(r)

idx = json.load(open("_live_si.json", encoding="utf-8"))["pages"]
idx_slugs = {p["slug"] for p in idx}
print("\npage06 in live index:", "page06-electrical.html" in idx_slugs)
print("page08 in live index:", "page08-electrical.html" in idx_slugs)
print("search.html in live index:", "search.html" in idx_slugs)

print("\n=== duplicate title groups (live) ===")
tc = Counter(r["Title"] for r in rows)
for t, c in tc.most_common(10):
    if c > 1:
        ex = [r["Page"] for r in rows if r["Title"] == t][:3]
        print(f"{c:3d}  {t[:80]}  e.g. {ex}")

print("\n=== schema for core pages ===")
for r in rows:
    if r["Page"].startswith("page0") or r["Page"].startswith("page1") or r["Page"].startswith("page2"):
        if r["Words"] and int(r["Words"]) > 300:
            print(f"{r['Page']:40s} {r['Schema']}")
