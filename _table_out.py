import csv
from collections import Counter

rows = list(csv.DictReader(open("_audit_work/live_pages.csv", encoding="utf-8")))
bad = [r for r in rows if r["Issues"]]
print("failures:", len(bad))
for r in bad:
    print("|", r["Page"], "|", r["HTTP"], "|", r["Status"], "|", r["Title"][:60], "|", r["H1"][:50], "|", (r["Meta"][:40] + "...") if r["Meta"] else "(none)", "|", r["Schema"], "|", r["Issues"], "|")

print("\n=== group counts for soft404 ===")
allrows = list(csv.DictReader(open("_audit_work/seo_audit_report.csv", encoding="utf-8")))
soft = [r for r in allrows if r["Status"] == "SOFT404"]
print("total soft404:", len(soft))
print("content/:", sum(1 for r in soft if r["Page"].startswith("content/")))
print("root:", sum(1 for r in soft if not r["Page"].startswith("content/")))
print("\nroot soft404 non-generated examples:")
for r in soft:
    p = r["Page"]
    if not p.startswith("content/") and not (p.startswith("page") and ("_" in p[4:] or p[4:6].isdigit() and "_" in p)):
        print(" ", p)
