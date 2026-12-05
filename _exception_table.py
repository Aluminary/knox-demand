import csv

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r for r in rows if r["fallback"] != "True"]
fb = [r for r in rows if r["fallback"] == "True"]

print("== FAILING REAL PAGES ==")
for r in sorted(real, key=lambda x: x["path"]):
    issues = []
    if len(r["desc"]) < 40:
        issues.append("META MISSING")
    if int(r["title_len"]) > 60:
        issues.append("TITLE>60")
    if issues:
        print(f"| {r['path']} | {r['status']} | {r['title'][:90]} | {r['h1'][:80]} | {'MISSING (0 ch)' if len(r['desc'])<40 else 'OK ('+r['desc_len']+' ch)'} | {r['types']} | {'; '.join(issues)} |")

print("\n== NON-PAGE SOFT 404s ==")
for r in sorted(fb, key=lambda x: x["path"]):
    if not r["path"].startswith("page"):
        print(f"| {r['path']} | {r['status']} | {r['title'][:90]} | {r['h1'][:80]} | MISSING (0 ch) | NONE | SOFT 404 - homepage served |")

print("\n== counts ==")
print("real", len(real), "fb", len(fb))
print("fb page files", sum(1 for r in fb if r["path"].startswith("page")))
print("fb other", [r["path"] for r in fb if not r["path"].startswith("page")])