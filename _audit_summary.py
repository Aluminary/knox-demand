import csv, json, os
from collections import Counter

rows = list(csv.DictReader(open("_audit_work/full_audit.csv", encoding="utf-8")))
ok = [r for r in rows if r["Status"] == "OK"]
print("live pages:", len(ok))
print("unique titles:", len({r["Title"] for r in ok}))
print("in index:", Counter(r["InIndex"] for r in ok))

print("\nnon-clean live pages:")
for r in ok:
    if r["Issues"]:
        print(r["Page"], "|", r["Issues"], "|", r["Title"][:70])

print("\nsearch-index slugs:", len({r["Page"] for r in ok if r["InIndex"] == "YES"}))
print("live pages not in index:", [r["Page"] for r in ok if r["InIndex"] == "NO"])

print("\nschema counts among live:")
from collections import Counter
print(Counter(r["Schema"] for r in ok).most_common(15))

print("\nbroken meta pages live:", [r["Page"] for r in ok if not r["Meta"]])

# local broken meta across root files only
import re
root = [f for f in os.listdir(".") if f.endswith(".html")]
bad = []
for f in root:
    raw = open(f, encoding="utf-8", errors="ignore").read(6000)
    if 'name="description"' in raw and not re.search(r'<meta[^>]*name="description"', raw):
        bad.append(f)
print("\nlocal root files with broken meta tag:", len(bad))
print(bad)
