import csv
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
core = [r for r in rows if r["fallback"] != "True" and (r["path"].startswith("page0") or r["path"].startswith("page1"))]
core = [r for r in core if int(r["path"][5:7]) <= 18 and "page08" not in r["path"]]
for r in sorted(core, key=lambda x: x["path"]):
    print(r["path"], r["desc_len"], "OK" if len(r["desc"]) >= 40 else "MISSING")