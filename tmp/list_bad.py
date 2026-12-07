import csv

rows = list(csv.DictReader(open("tmp/audit_5cd_20261206_2020.csv", encoding="utf-8-sig")))
bad = [r["path"] for r in rows if r["ld_bad_hosts"] not in ("0", "")]
print(len(bad))
print("\n".join(bad))