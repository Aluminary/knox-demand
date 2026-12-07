import csv

rows = list(csv.DictReader(open("_audit_run4/audit.csv", encoding="utf-8")))
print("2 H1 pages:", [(r["page"], r["h1_count"]) for r in rows if r["h1_count"] != "1"])
print("title 50-60:", [(r["page"], r["title_len"], r["title"]) for r in rows if 50 <= int(r["title_len"]) <= 60])
print("title >60:", [(r["page"], r["title_len"], r["title"]) for r in rows if int(r["title_len"]) > 60])
print()
print("no meta:", [r["page"] for r in rows if r["meta_len"] == "0"])
print()
print("homepage-ish rows:")
for r in rows:
    if r["page"] in ("index.html", "search.html"):
        print(r["page"], r["http"], r["title"], r["h1_count"], r["meta_len"], r["ld_types"])