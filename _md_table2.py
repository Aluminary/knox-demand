import csv

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
real = [r for r in rows if r["fallback"] != "True"]
fb = [r for r in rows if r["fallback"] == "True"]

def clean(s):
    return s.replace("|", "\\|").replace("\n", " ")

print("== failing real pages ==")
for r in sorted(real, key=lambda x: x["path"]):
    issues = []
    if len(r["desc"]) < 40:
        issues.append("FAIL: no meta description")
    if int(r["title_len"]) > 60:
        issues.append("FAIL: title >60 chars")
    if issues:
        meta = "MISSING (0 ch)" if len(r["desc"]) < 40 else f"OK ({r['desc_len']} ch)"
        print(f"| {r['path']} | {r['status']} | {clean(r['title'])} | {clean(r['h1'])} | {meta} | {r['types']} | {'; '.join(issues)} |")

print("\n== non-page soft 404s ==")
for r in sorted(fb, key=lambda x: x["path"]):
    if not r["path"].startswith("page"):
        print(f"| {r['path']} | {r['status']} | {clean(r['title'])} | {clean(r['h1'])} | MISSING (0 ch) | NONE | SOFT 404 — homepage served |")