import csv
from collections import Counter

rows = list(csv.DictReader(open(r"C:\Users\Nathans first comput\knox\_audit_work\seo_audit.csv", encoding="utf-8")))
titles = Counter(r["Title"] for r in rows if r["Title"])
dups = {t: c for t, c in titles.items() if c > 1}
print("pages:", len(rows), "unique titles:", len(titles), "duplicate title groups:", len(dups))
print("pages with duplicate titles:", sum(dups.values()))
for t, c in sorted(dups.items(), key=lambda x: -x[1])[:15]:
    print(c, "|", t[:110])

h1s = Counter(r["H1"] for r in rows if r["H1"])
dh = {t: c for t, c in h1s.items() if c > 1}
print("\nunique H1:", len(h1s), "duplicate H1 groups:", len(dh), "pages:", sum(dh.values()))
for t, c in sorted(dh.items(), key=lambda x: -x[1])[:10]:
    print(c, "|", t[:100])