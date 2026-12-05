import csv
rows = list(csv.DictReader(open("_audit_run3/knox_audit_report.csv", encoding="utf-8")))
for r in rows:
    if r["status"] != "OK":
        print(r["page"], "|", r["http"], "|", r["schema"], "|", r["schema_malformed"], "|", r["canonical"], "|", r["status"])