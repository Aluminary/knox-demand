import json, csv

D = json.load(open("_audit_live_final.json"))
rows = []
for r in D:
    p = r["path"]
    if r["fallback"] and p != "index.html":
        rows.append([p, r["status"], "[homepage fallback - soft 404]", 1, "n/a (homepage)", "n/a (homepage)",
                    "SOFT_404", r["final_url"].replace("https://5cd66aa1.knox-demand.pages.dev", ""), "no"])
        continue
    if p == "index.html":
        rows.append([p, r["status"], r["title"], r["h1_count"], r["meta_len"], "2 (Organization, Article)",
                    "OK", r["final_url"].replace("https://5cd66aa1.knox-demand.pages.dev", ""), "yes"])
        continue
    status = "OK"
    if r["meta_len"] == 0:
        status = "WARN_META_MISSING"
    elif r["meta_len"] < 140:
        status = "WARN_META"
    if r["title_len"] < 50 or r["title_len"] > 60:
        status += "+WARN_TITLE"
    if r["h1_count"] != 1:
        status += "+WARN_H1"
    if r["schema_count"] != 1 or "INVALID_JSON" in r["schema_types"]:
        status += "+WARN_SCHEMA"
    rows.append([p, r["status"], r["title"], r["h1_count"], r["meta_len"], ",".join(r["schema_types"]),
                 status, r["final_url"].replace("https://5cd66aa1.knox-demand.pages.dev", ""), "yes" if r["si_present"] else "no"])

with open("_SEO_AUDIT_2026-12-04.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["Page", "HTTP", "Title", "H1", "Meta", "Schema", "Status", "Final URL", "In Search Index"])
    w.writerows(rows)

from collections import Counter
print("rows:", len(rows))
print(Counter(r[6] for r in rows).most_common(20))
print("\nOK rows:", sum(1 for r in rows if r[6] == "OK"))
print("soft404:", sum(1 for r in rows if r[6] == "SOFT_404"))
print("warn meta missing:", sum(1 for r in rows if "WARN_META_MISSING" in r[6]))
print("warn title:", sum(1 for r in rows if "WARN_TITLE" in r[6]))
print("warn h1:", sum(1 for r in rows if "WARN_H1" in r[6]))
print("\nFirst 10 data rows:")
for r in rows[:10]:
    print(r)