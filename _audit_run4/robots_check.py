import csv
from collections import Counter

rows = list(csv.DictReader(open("_audit_run4/audit.csv", encoding="utf-8")))
print(Counter(r["robots"] for r in rows).most_common(10))
print()
print("empty robots pages:", [r["page"] for r in rows if not r["robots"]])