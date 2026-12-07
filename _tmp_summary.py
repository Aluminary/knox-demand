import csv
rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
print(len(rows), "rows;", sum(1 for r in rows if r["status"] == "OK"), "OK;", sum(1 for r in rows if r["status"] != "OK"), "issues")
print("files:")
import os
for f in ["_audit_fresh_5cd.py", "_audit_5cd66aa1_fresh_20261206.csv", "SEO_AUDIT_2026-12-06_5cd66aa1_fresh.md"]:
    print(" ", f, os.path.getsize(f), "bytes")