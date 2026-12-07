import csv

rows = list(csv.DictReader(open("_audit_run4/audit.csv", encoding="utf-8")))
for r in rows:
    if r["page"] in ("index.html", "page04-hvac-filter.html", "page18-winterize.html"):
        print(r["page"], "| http", r["http"], "| bytes", r["bytes"], "| title", r["title"][:80],
              "| h1", r["h1_count"], "| meta", r["meta_len"], "| ld", r["ld_types"],
              "| robots", repr(r["robots"]), "| canon", repr(r["canonical"]))