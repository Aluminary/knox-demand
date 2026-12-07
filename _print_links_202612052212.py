import csv

rows = list(csv.DictReader(open("_internal_links_20261205.csv", encoding="utf-8-sig")))
for r in rows:
    if r["links"]:
        print(r["path"], "->", r["links"])