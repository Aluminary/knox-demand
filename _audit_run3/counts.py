import json, os, re
si = json.load(open("/tmp/si.json"))["pages"]
print("SI entries:", len(si))
print("empty descriptions:", sum(1 for p in si if not (p.get("description") or "").strip()))
print("descriptions <120:", sum(1 for p in si if len(p.get("description") or "") < 120))
print("empty keywords:", sum(1 for p in si if not (p.get("keywords") or "").strip()))

# 478 extra non-search homepage copies
ex = json.load(open("_audit_run3/results_extra.json"))
copies = [r for r in ex if r["size"] == 7159]
print("\nextra total:", len(ex), "homepage copies:", len(copies), "other:", len(ex) - len(copies))
print("other:", [(r["slug"], r["size"]) for r in ex if r["size"] != 7159])

# non-OK rows from CSV
rows = list(__import__("csv").DictReader(open("_audit_run3/knox_audit_report.csv", encoding="utf-8")))
issues = [r for r in rows if r["status"] != "OK"]
print("\nCSV rows:", len(rows), "issues:", len(issues))
print("issue reasons:")
from collections import Counter
c = Counter()
for r in issues:
    if not r["meta"]: c["meta"] += 1
    if r["schema_malformed"]: c["schema_url"] += 1
    if not r["h1"]: c["h1"] += 1
    if not r["schema"] or r["schema"] == "NONE": c["no_schema"] += 1
    if r["canonical"] == "NO": c["no_canonical"] += 1
print(c)