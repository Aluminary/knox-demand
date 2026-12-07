import csv, re
from collections import Counter
rows = list(csv.DictReader(open(r"C:/Users/Nathans first comput/knox/SEO_AUDIT_2026-12-05_1600.csv", encoding="utf-8")))

def clean_status(s):
    s = re.sub(r";?\s*canonical 0", "", s)
    s = re.sub(r";?\s*noindex header", "", s)
    s = re.sub(r";\s*$", "", s)
    return s

c = Counter()
for r in rows:
    s = clean_status(r["status"])
    if s.startswith("FAIL"):
        c["FAIL"] += 1
    elif s.startswith("WARN"):
        c["WARN"] += 1
    else:
        c["OK"] += 1
print("page-level only (canonical/noindex removed):", c)
print("total", len(rows))
