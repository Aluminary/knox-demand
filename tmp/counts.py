import csv

rows = list(csv.DictReader(open("tmp/audit_5cd_20261206_2020.csv", encoding="utf-8-sig")))
print("noindex header", sum(1 for r in rows if "noindex" in r["x_robots_header"].lower()))
print("noindex meta", sum(1 for r in rows if "noindex" in r["meta_robots"].lower()))
print("canonical missing", sum(1 for r in rows if not r["canonical"]))
print("http200", sum(1 for r in rows if r["http"] == "200"))
print("title empty", sum(1 for r in rows if not r["title"]))
print("meta empty", sum(1 for r in rows if not r["meta"]))
print("h1 zero", sum(1 for r in rows if r["h1_count"] == "0"))
print("ld zero", sum(1 for r in rows if r["ld_valid"] == "0"))
print("ld bad", sum(1 for r in rows if r["ld_bad"] not in ("0", "")))
print("ld bad host", sum(1 for r in rows if r["ld_bad_hosts"] not in ("0", "")))