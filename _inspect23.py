import csv, os

work = r"C:\Users\Nathans first comput\knox\_audit_work"
body = {r["Page"]: int(r["BodyChars"]) for r in csv.DictReader(open(os.path.join(work, "body_lengths.csv"), encoding="utf-8"))}
rows = {r["Page"]: r for r in csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8"))}
items = sorted(body.items(), key=lambda x: -x[1])
print("pages >=800:", sum(1 for v in body.values() if v >= 800))
for slug, v in items:
    if v >= 800:
        r = rows[slug]
        print(f"{v:5d} | {slug} | {r['Status']} | {r['Title'][:90]}")