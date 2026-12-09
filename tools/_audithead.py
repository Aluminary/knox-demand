import subprocess, csv, os

# what checks does the project audit run?
src = open("tools/audit_site.py", encoding="utf-8").read()
import re
print([l.strip() for l in src.splitlines() if "check" in l.lower() and "def " in l][:20])
print("---- csv header ----")
with open("tools/site_audit.csv", encoding="utf-8", errors="ignore") as fh:
    r = csv.reader(fh)
    header = next(r)
print(header)
rows = list(r)
print("rows:", len(rows))
for row in rows[:3]:
    print(row)