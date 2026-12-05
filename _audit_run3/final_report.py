import json, re, os, csv, urllib.request
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
si = json.load(open("/tmp/si.json"))["pages"]
si_slugs = [p["slug"] for p in si]
res = {r["slug"]: r for r in json.load(open("_audit_run3/results.json"))}
schema = {r["slug"]: r for r in json.load(open("_audit_run3/schema_scan.json"))}
extra = {r["slug"]: r for r in json.load(open("_audit_run3/results_extra.json"))}

# add search.html if present
search = extra.get("search.html")

def schema_types(slug):
    return res[slug]["ld_types"] if slug in res else []

rows = []
for slug in si_slugs:
    r = res[slug]
    types = schema_types(slug)
    malformed = bool(schema.get(slug, {}).get("malformed_urls"))
    rows.append({
        "page": slug,
        "http": r["status"],
        "title": r["title"] or "",
        "h1": r["h1"] or "",
        "meta": r["meta"] or "",
        "schema": ",".join(types) if types else "NONE",
        "schema_blocks": r["ld_blocks"],
        "schema_malformed": "YES" if malformed else "",
        "canonical": "YES" if r["canonical"] else "NO",
        "status": "OK" if (r["status"] == 200 and r["title"] and r["meta"] and r["h1"] and types and not malformed) else "ISSUES",
    })

# search page
if search:
    rows.append({
        "page": "search.html",
        "http": search["status"],
        "title": search["title"] or "",
        "h1": search["h1"] or "",
        "meta": search["meta"] or "",
        "schema": ",".join(schema_types("search.html")) or "NONE",
        "schema_blocks": search["ld_blocks"],
        "schema_malformed": "",
        "canonical": "YES" if search["canonical"] else "NO",
        "status": "OK" if (search["status"] == 200 and search["title"] and search["h1"] and schema_types("search.html")) else "ISSUES",
    })

with open("_audit_run3/knox_audit_report.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print("rows:", len(rows))
print("status:", Counter(r["status"] for r in rows))
print("http:", Counter(r["http"] for r in rows))
print("no meta:", [r["page"] for r in rows if not r["meta"]])
print("no h1:", [r["page"] for r in rows if not r["h1"]])
print("no schema:", [r["page"] for r in rows if r["schema"] == "NONE"])
print("malformed schema:", [r["page"] for r in rows if r["schema_malformed"]])
print("no canonical:", sum(1 for r in rows if r["canonical"] == "NO"))
print("schema types:", Counter(t for r in rows for t in r["schema"].split(",") if t and t != "NONE"))

tc = Counter(r["title"].strip().lower() for r in rows)
dups = {t: c for t, c in tc.items() if c > 1}
print("duplicate title groups:", len(dups), "pages:", sum(dups.values()))
for t, c in list(dups.items())[:20]:
    print("  DUP", c, "|", t)

ml = [len(r["meta"]) for r in rows if r["meta"]]
tl = [len(r["title"]) for r in rows if r["title"]]
print("meta len avg/min/max:", round(sum(ml)/len(ml),1), min(ml), max(ml))
print("title len avg/min/max:", round(sum(tl)/len(tl),1), min(tl), max(tl))
print("meta 150-160:", sum(1 for x in ml if 150 <= x <= 160), "of", len(ml))
print("title 50-60:", sum(1 for x in tl if 50 <= x <= 60), "of", len(tl))
print("shortest titles:")
for r in sorted(rows, key=lambda x: len(x["title"]))[:10]:
    print("  ", len(r["title"]), r["page"], "|", r["title"])
print("\nCSV:", os.path.abspath("_audit_run3/knox_audit_report.csv"))