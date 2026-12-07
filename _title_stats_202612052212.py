import csv
from collections import Counter

rows = list(csv.DictReader(open("_audit_5cd66aa1_20261205_final2.csv", encoding="utf-8-sig")))
titles = Counter(r["title"] for r in rows if r["title"])
print("pages:", len(rows))
print("distinct titles:", len(titles))
print("pages in duplicate groups:", sum(n for n in titles.values() if n > 1))
print("singleton titles:", sum(1 for n in titles.values() if n == 1))
print("top:", titles.most_common(5))