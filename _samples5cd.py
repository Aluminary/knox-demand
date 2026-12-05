import csv
rows = {r["path"]: r for r in csv.DictReader(open("_audit_5cd66aa1_now.csv", encoding="utf-8-sig"))}
for p in ["/page23_hvac-furnace-repair.html", "/page25_hvac-boiler-repair.html",
          "/page100_home-repair-home-repairs.html", "/page134_appliances-appliance-repair.html"]:
    r = rows.get(p)
    if r:
        print(p, "|", r["title"], "| H1:", r["h1"][:80], "| meta:", r["meta"][:80], "| schema:", r["schema"])
    else:
        print("MISSING", p)
