#!/usr/bin/env python3
"""Build the requested Page|HTTP|Title|H1|Meta|Schema|Status table + summary."""
import csv
import json
from collections import Counter

D = "_audit_run/knox_audit_2026-12-05.json"
OUT = "_audit_run/SEO_report_2026-12-05.csv"
rows = json.load(open(D, encoding="utf-8"))

def status(r):
    issues = []
    if r["soft_404"]:
        issues.append("SOFT-404 (homepage)")
    if r["http"] == "308":
        issues.append("308 redirect")
    if not r["meta"]:
        issues.append("no meta description")
    if not r["h1"]:
        issues.append("no H1")
    if r["ld_blocks"] == 0:
        issues.append("no JSON-LD")
    if r["ld_bad"]:
        issues.append("invalid JSON-LD")
    if r["broken_host"]:
        issues.append(f"broken host x{r['broken_host']}")
    if not r["canonical"]:
        issues.append("no canonical")
    return "OK" if not issues else "; ".join(issues)

out = []
for r in sorted(rows, key=lambda x: x["page"]):
    out.append({
        "Page": r["page"],
        "HTTP": f'{r["http"]}' + (f'->{r["final_http"]}' if r["http"] == "308" else ""),
        "Title": r["title"],
        "H1": r["h1"],
        "Meta": "yes" if r["meta"] else "MISSING",
        "Schema": r["schema"] if r["schema"] != "NONE" else "MISSING",
        "Status": status(r),
    })

with open(OUT, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status"])
    w.writeheader()
    w.writerows(out)

print("rows:", len(out))
print("\nstatus buckets (first token):")
print(Counter(s.split(";")[0] for s in (o["Status"] for o in out)).most_common(12))

print("\nclean pages:", sum(1 for o in out if o["Status"] == "OK"))
print("with any issue:", sum(1 for o in out if o["Status"] != "OK"))

print("\n=== all non-OK rows ===")
for o in out:
    if o["Status"] != "OK":
        print(f'{o["Page"]:<50} {o["HTTP"]:<9} {o["Status"]}')

print("\n=== schema values ===")
print(Counter(o["Schema"] for o in out))
print("\n=== meta values ===")
print(Counter(o["Meta"] for o in out))