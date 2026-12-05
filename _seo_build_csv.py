#!/usr/bin/env python3
import json, csv, collections, re, os

R = json.load(open("_audit_run4.json", encoding="utf-8"))

def schema_str(r):
    types = r.get("ld_types") or []
    if r["ld_bad"]:
        return "INVALID JSON"
    if not types:
        return "NONE"
    return ", ".join(str(t) for t in types)

def status(r):
    issues = []
    if r["status"] != 200:
        issues.append("HTTP")
    if not r.get("title"):
        issues.append("TITLE")
    if r["h1_count"] == 0:
        issues.append("H1")
    if not r.get("desc"):
        issues.append("META")
    if r["ld_blocks"] == 0 or r["ld_bad"]:
        issues.append("SCHEMA")
    elif r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]:
        issues.append("FAQ-ONLY")
    if not r.get("canonical"):
        issues.append("CANONICAL")
    if r.get("robots") == "noindex":
        issues.append("NOINDEX")
    return "FAIL: " + ", ".join(issues) if issues else "PASS"

rows = []
for r in sorted(R, key=lambda x: x["slug"]):
    rows.append({
        "Page": r["slug"],
        "HTTP": r["status"],
        "Title": r.get("title") or "",
        "H1": (r["h1"][0] if r["h1"] else f"({r['h1_count']})"),
        "Meta": (str(len(r["desc"])) if r.get("desc") else "MISSING"),
        "Schema": schema_str(r),
        "Status": status(r),
    })

with open("SEO_AUDIT_2026-12-04.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status"])
    w.writeheader()
    w.writerows(rows)

print("wrote SEO_AUDIT_2026-12-04.csv", len(rows))
print("\nstatus counts:")
print(collections.Counter(r["Status"].split(":")[0] for r in rows))
print("\nFAQ-only list with meta:")
for r in R:
    if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]:
        print(f"  {r['slug']:50} meta={'YES' if r.get('desc') else 'NO '} ({len(r.get('desc') or '')})")
print("\nduplicate title groups / pages:")
tc = collections.Counter(r["title"] for r in R if r.get("title"))
dups = {k: v for k, v in tc.items() if v > 1}
print("groups:", len(dups), "pages:", sum(dups.values()))
for k, v in sorted(dups.items(), key=lambda x: -x[1])[:15]:
    print(f"  {v:3}x {k[:100]}")
print("\nno canonical:", sum(1 for r in R if not r.get("canonical")))
print("noindex:", sum(1 for r in R if r.get("robots") == "noindex"))
print("meta <120:", sum(1 for r in R if r.get("desc") and len(r["desc"]) < 120))
print("meta 92-119:", sum(1 for r in R if r.get("desc") and 92 <= len(r["desc"]) < 120))
