import csv, json, os
from collections import Counter

audit = list(csv.DictReader(open("_audit_work/full_audit.csv", encoding="utf-8")))
wc = {r["slug"]: int(r["words"]) for r in csv.DictReader(open("_audit_work/wordcounts.csv", encoding="utf-8"))}

def words_for(page):
    if page in wc:
        return wc[page]
    return ""

rows = []
for r in audit:
    p = r["Page"]
    w = words_for(p)
    thin = ""
    if r["Status"] == "OK" and w:
        thin = "YES" if w < 300 else "NO"
    rows.append({
        "Page": p,
        "HTTP": r.get("HTTP", ""),
        "Title": r.get("Title", ""),
        "H1": r.get("H1", ""),
        "Meta": r.get("Meta", ""),
        "Schema": r.get("Schema", ""),
        "Status": r.get("Status", ""),
        "InIndex": r.get("InIndex", ""),
        "Words": w,
        "Thin(<300)": thin,
        "Issues": r.get("Issues", ""),
    })

cols = ["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status", "InIndex", "Words", "Thin(<300)", "Issues"]
with open("_audit_work/seo_audit_report.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader(); w.writerows(rows)

live = [r for r in rows if r["Status"] == "OK"]
with open("_audit_work/live_pages.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader(); w.writerows(live)

print("all rows:", len(rows), "live rows:", len(live))
print("live clean:", sum(1 for r in live if not r["Issues"]))
print("live with issues:", sum(1 for r in live if r["Issues"]))
print("live thin:", sum(1 for r in live if r["Thin(<300)"] == "YES"))
print("live words avg:", round(sum(int(r["Words"]) for r in live if r["Words"]) / len([r for r in live if r["Words"]]), 1))
print("unique titles live:", len({r["Title"] for r in live}))
print("soft404:", sum(1 for r in rows if r["Status"] == "SOFT404"))
print("root files:", len([f for f in os.listdir(".") if f.endswith(".html") and not f.startswith("_live")]))
