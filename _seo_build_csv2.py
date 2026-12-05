#!/usr/bin/env python3
import json, csv, collections

R = json.load(open("_audit_run4.json", encoding="utf-8"))
tc = collections.Counter(r["title"] for r in R if r.get("title"))

def schema_str(r):
    types = r.get("ld_types") or []
    if r["ld_bad"]:
        return "INVALID JSON"
    if not types:
        return "NONE"
    return ", ".join(str(t) for t in types)

def status(r):
    if r["status"] != 200:
        return "FAIL: HTTP"
    if not r.get("title"):
        return "FAIL: title"
    if r["h1_count"] == 0:
        return "FAIL: H1"
    if r["ld_blocks"] == 0 or r["ld_bad"]:
        return "FAIL: schema"
    if not r.get("desc"):
        return "WARN: no meta"
    if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]:
        return "WARN: FAQ-only"
    return "PASS"

def notes(r):
    n = []
    if not r.get("desc"):
        n.append("missing meta description")
    if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]:
        n.append("FAQPage only, no Article")
    if r.get("canonical") is None:
        n.append("no canonical")
    if r.get("robots") == "noindex":
        n.append("X-Robots-Tag: noindex")
    if r.get("title") and tc[r["title"]] > 1:
        n.append(f"duplicate title x{tc[r['title']]}")
    if r.get("desc") and len(r["desc"]) < 120:
        n.append(f"meta {len(r['desc'])} chars")
    return "; ".join(n) if n else ""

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
        "Notes": notes(r),
    })

with open("SEO_AUDIT_2026-12-04.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status", "Notes"])
    w.writeheader()
    w.writerows(rows)

print("rows:", len(rows))
print("status:", collections.Counter(r["Status"] for r in rows))
print("\ncore pages 01-18 + homepage/search:")
core = [r for r in rows if r["Page"].startswith("page") and int(r["Page"][4:6].split("-")[0]) <= 18]
for r in core:
    print(f"{r['Page']:32} {r['HTTP']} {r['Status']:18} meta={r['Meta']:>8} schema={r['Schema']}")
