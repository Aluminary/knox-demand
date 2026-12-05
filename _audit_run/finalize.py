import csv, json, shutil, os

src = "_audit_run/audit_full.csv"
dst = "_audit_run/knox_audit_5cd66aa1_2026-12-05.csv"
shutil.copy(src, dst)
rows = list(csv.DictReader(open(dst, encoding="utf-8")))
print("rows:", len(rows))
print("cols:", list(rows[0].keys()))
print("FAIL:", sum(1 for r in rows if r["Status"] == "FAIL"))
print("PASS:", sum(1 for r in rows if r["Status"] == "PASS"))

# top-level issue counts
from collections import Counter
c = Counter()
for r in rows:
    for i in filter(None, r["Issues"].split(";")):
        c[i] += 1
print("\nissues:")
for k, v in c.most_common():
    print(f"  {k:22s} {v}")

# pages with 4 issues
multi = [r for r in rows if len(r["Issues"].split(";")) >= 4]
print("\npages with >=4 issues:", len(multi))
print("first 10:", [r["Page"] for r in multi[:10]])