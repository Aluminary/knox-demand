import csv, json
from collections import Counter, defaultdict

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r for r in rows if r["fallback"] != "True"]
fb = [r["path"] for r in rows if r["fallback"] == "True"]

print("total tested:", len(rows), "real:", len(real), "fallback:", len(fb))
print("fallback page files:", sum(1 for p in fb if p.startswith("page")))
print("fallback other:", [p for p in fb if not p.startswith("page")])

by_title = defaultdict(list)
by_desc = defaultdict(list)
for r in real:
    by_title[r["title"].strip().lower()].append(r["path"])
    if len(r["desc"]) > 40:
        by_desc[r["desc"].strip().lower()].append(r["path"])
dup_titles = {t: v for t, v in by_title.items() if len(v) > 1}
dup_descs = {d: v for d, v in by_desc.items() if len(v) > 1}
print("\nunique titles:", len(by_title), "of", len(real))
print("duplicate title groups:", len(dup_titles), "pages in dup groups:", sum(len(v) for v in dup_titles.values()))
print("unique descriptions:", len(by_desc), "of", sum(1 for r in real if len(r['desc']) > 40))
print("duplicate desc groups:", len(dup_descs), "pages in dup groups:", sum(len(v) for v in dup_descs.values()))
print("\ntop duplicate title groups:")
for t, v in sorted(dup_titles.items(), key=lambda x: -len(x[1]))[:8]:
    print(f"  {len(v)}x {t[:80]} -> {v[:4]}")
print("\ntop duplicate desc groups:")
for d, v in sorted(dup_descs.items(), key=lambda x: -len(x[1]))[:8]:
    print(f"  {len(v)}x {d[:80]} -> {v[:4]}")

print("\nblank robots meta pages:")
print([r["path"] for r in real if not r.get("robots")])

print("\nmissing desc pages:")
print([r["path"] for r in real if len(r["desc"]) < 40])

print("\nFAQ-only pages count:", sum(1 for r in real if "FAQPage" in r["types"] and "Article" not in r["types"]))
print("pages with no schema:", sum(1 for r in real if not r["types"]))