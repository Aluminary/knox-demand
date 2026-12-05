import csv

rows = list(csv.DictReader(open("audit_tmp/audit_live.csv", encoding="utf-8")))
print("== missing meta description ==")
for r in rows:
    if not r["meta"]:
        print(" ", r["slug"], "|", r["title"][:100])
print("\n== missing meta robots ==")
for r in rows:
    if not r["meta_robots"]:
        print(" ", r["slugs"] if "slugs" in r else r["slug"], "|", r["title"][:90])
print("\n== pages with 2 ld blocks ==")
for r in rows:
    if r["ld_blocks"] != "1":
        print(" ", r["slug"], r["ld_blocks"], r["ld_types"])
print("\n== FAQPage pages ==")
print([r["slug"] for r in rows if "FAQPage" in r["ld_types"]])
print("\n== no canonical ==")
print("count:", sum(1 for r in rows if not r["canonical"]))
print("\n== long title >60 ==")
for r in rows:
    if len(r["title"]) > 60:
        print(" ", len(r["title"]), r["slug"], r["title"])
print("\n== title top 5 longest ==")
for r in sorted(rows, key=lambda x: -len(x["title"]))[:5]:
    print(" ", len(r["title"]), r["slug"], r["title"])