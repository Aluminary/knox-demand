import csv
rows = list(csv.DictReader(open("_audit_run2/audit.csv", encoding="utf-8")))
bug = [r["slug"] for r in rows if r["urlbug"] == "True"]
print("urlbug count:", len(bug))
print(bug)
print("\nld_bad total:", sum(1 for r in rows if r["ld_bad"] != "0"))
print("ld_blocks=0:", sum(1 for r in rows if r["ld_blocks"] == "0"))
print("status not 200:", [(r["slug"], r["status"]) for r in rows if r["status"] != "200"])
print("h1 not 1:", [(r["slug"], r["h1_count"]) for r in rows if r["h1_count"] != "1"])
print("meta len 0:", sum(1 for r in rows if int(r["meta_len"] or 0) == 0))