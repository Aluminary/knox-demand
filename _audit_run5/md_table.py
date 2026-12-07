#!/usr/bin/env python3
import csv, os

OUT = r"C:\Users\Nathans first comput\knox\_audit_run5"
rows = list(csv.DictReader(open(os.path.join(OUT, "audit_final.csv"), encoding="utf-8")))
fails = [r for r in rows if r["final_status"] == "FAIL"]
fails.sort(key=lambda r: r["slug"])

print("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
print("|---|---|---|---|---|---|---|")
for r in fails:
    title = r["title"].replace(" | ", " — ").replace("|", "\\|")
    h1 = r["h1"].replace(" | ", " — ").replace("|", "\\|")
    meta = "NO" if not r["meta"] else f"YES ({len(r['meta'])} chars)"
    status = "FAIL — " + r["reasons"].replace("; ", "; ")
    print(f"| {r['slug']} | {r['status']} | {title[:95]} | {h1[:60]} | {meta} | {r['schema'][:28]} | {status} |")
print("\ncount", len(fails))
