import csv
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
for r in rows[:6]:
    print(r["path"], "||TITLE:", r["title"][:80], "||H1:", r["h1"][:80])
    print()