import csv, os
from collections import Counter, defaultdict

work = r"C:\Users\Nathans first comput\knox\_audit_work"
body = {r["Page"]: int(r["BodyChars"]) for r in csv.DictReader(open(os.path.join(work, "body_lengths.csv"), encoding="utf-8"))}
rows = {r["Page"]: r for r in csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8"))}

vals = sorted(body.values(), reverse=True)
print("pages", len(body), "min", min(vals), "median", vals[len(vals)//2], "max", max(vals))
bins = [(0, 800), (800, 1000), (1000, 1500), (1500, 2000), (2000, 3000), (3000, 10**9)]
for a, b in bins:
    print(f"{a}-{b if b < 10**9 else '+'}:", sum(1 for v in vals if a <= v < b))

print("\nLongest 15:")
for slug, v in sorted(body.items(), key=lambda x: -x[1])[:15]:
    print(f"{v:5d} | {slug} | {rows[slug]['Title'][:80]}")

print("\nShortest 10:")
for slug, v in sorted(body.items(), key=lambda x: x[1])[:10]:
    print(f"{v:5d} | {slug} | {rows[slug]['Title'][:80]}")

# duplicate title group vs body length
titles = Counter(r["Title"] for r in rows.values() if r["Title"])
dups = {t: c for t, c in titles.items() if c > 1}
dup_pages = [s for s, r in rows.items() if r["Title"] in dups]
print("\nduplicate-title pages:", len(dup_pages), "median body:", sorted(body[s] for s in dup_pages)[len(dup_pages)//2])
print("unique-title pages median body:", sorted(body[s] for s in rows if rows[s]["Title"] not in dups)[:5], "...")