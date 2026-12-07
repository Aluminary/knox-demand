import csv

src = "_audit_5cd66aa1_20261205_final2.csv"
rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))

out = "_audit_5cd66aa1_20261205_1711_clean.csv"
with open(out, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status", "Body chars", "In search-index"])
    for r in rows:
        w.writerow([
            r["path"],
            r["http"],
            r["title"],
            r["h1"],
            r["meta"],
            r["schema"],
            r["status"],
            r["body_chars"],
            "yes" if r["in_si"] == "True" else "no",
        ])
print("rows:", len(rows))
print("wrote", out)