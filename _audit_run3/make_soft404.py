import json, csv, os
ex = json.load(open("_audit_run3/results_extra.json"))
copies = [r for r in ex if r["size"] == 7159]
with open("_audit_run3/soft404_pages.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["slug", "http", "served_bytes", "title", "issue"])
    for r in copies:
        w.writerow([r["slug"], r["status"], r["size"], r["title"], "200 but serves homepage (soft 404); not in search index"])
print("soft404 rows:", len(copies))
print("other extra:", [(r["slug"], r["size"]) for r in ex if r["size"] != 7159])