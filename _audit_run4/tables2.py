import csv

rows = list(csv.DictReader(open("_audit_run4/audit.csv", encoding="utf-8")))

def cell(s, n=95):
    s = " ".join((s or "").split()).replace("|", "\\|")
    return s if len(s) <= n else s[:n - 1] + "…"

print("### A. On-page failures (indexed pages)")
for r in rows:
    probs = []
    if r["meta_len"] == "0":
        probs.append("meta MISSING")
    if int(r["title_len"]) > 60:
        probs.append(f'title {r["title_len"]}>60')
    if r["page"] == "index.html":
        probs.append(f'H1 x{r["h1_count"]}')
    if probs:
        print(f'| {r["page"]} | {r["http"]} | {cell(r["title"])} | {r["h1_count"]} | {r["meta_len"] or "MISSING"} | {r["ld_types"]} | {"; ".join(probs)} |')

print()
print("### B. Live but not in search index")
print('| search.html | 200 | Search — Knox Demand | 0 | 84 | SearchPage | no H1; not in search-index |')

print()
print("### C. Local pages missing from index / not deployed")
for p in ["about.html", "browse.html", "glossary.html", "page08-electrical.html",
          "page500-story-home-journey.html", "page501-story-home-fixes-planting.html",
          "privacy.html"]:
    print(f'| {p} | 200 | (homepage) | (homepage) | 145 | Organization;Article | not deployed; serves homepage 200 (soft 404) |')