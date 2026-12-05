#!/usr/bin/env python3
"""Final per-page table: Page | HTTP | Title | H1 | Meta | Schema | Status (site-wide issues separate)."""
import csv
import json
from collections import Counter

D = "_audit_run/knox_audit_2026-12-05.json"
OUT = "_audit_run/SEO_report_2026-12-05.csv"
rows = json.load(open(D, encoding="utf-8"))


def status(r):
    issues = []
    if r["soft_404"]:
        issues.append("SOFT-404")
    if not r["meta"]:
        issues.append("NO META")
    if not r["h1"]:
        issues.append("NO H1")
    if r["ld_blocks"] == 0:
        issues.append("NO SCHEMA")
    if r["ld_bad"]:
        issues.append("BAD JSON-LD")
    if r["broken_host"]:
        issues.append(f"BROKEN HOST x{r['broken_host']}")
    return "OK" if not issues else " + ".join(issues)


out = []
for r in sorted(rows, key=lambda x: x["page"]):
    out.append({
        "Page": r["page"],
        "HTTP": ("308->200" if r["http"] == "308" else "200"),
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
print("OK:", sum(1 for o in out if o["Status"] == "OK"))
print("non-OK:", sum(1 for o in out if o["Status"] != "OK"))
print("\nstatus values:")
for k, v in Counter(o["Status"] for o in out).most_common():
    print(f"  {v:>4}  {k}")

print("\nnon-OK rows:")
for o in out:
    if o["Status"] != "OK":
        print(f'{o["Page"]:<55} {o["HTTP"]:<9} {o["Status"]:<28} {o["Title"][:50]}')