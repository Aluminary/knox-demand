import csv, collections
rows=list(csv.DictReader(open("_audit_5cd66aa1_20261206_full.csv",encoding="utf-8-sig")))
dups=collections.Counter(r["title"] for r in rows)
print("unique titles", len(dups), "of", len(rows))
print("\nTOP DUPLICATE TITLES")
for t,c in dups.most_common(25):
    print(f"{c:3}  {t}")
print("\nPages with duplicate title (count):", sum(1 for t,c in dups.items() if c>1))
print("Pages involved in duplicate titles:", sum(c for t,c in dups.items() if c>1))
print("\nSample duplicate groups:")
shown=0
for t,c in dups.items():
    if c>1 and shown<8:
        print("="*90)
        print(c, t)
        for r in rows:
            if r["title"]==t:
                print("  ", r["path"], "| H1:", r["h1"][:80], "| schema:", r["schema"])
        shown+=1
