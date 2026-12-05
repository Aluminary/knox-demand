import csv, json

rows = list(csv.DictReader(open("_audit_run3/knox_audit_report.csv", encoding="utf-8")))
by = {r["page"]: r for r in rows}

# about/glossary are homepage placeholders, not in SI
extra = {r["slug"]: r for r in json.load(open("_audit_run3/results_extra.json"))}

def cell(s, n=90):
    s = (s or "").replace("|", "\\|").replace("\n", " ")
    return s if len(s) <= n else s[:n - 1] + "…"

order = [
    "index.html", "page01-afford.html", "page02-preapproval.html", "page03-leaky-faucet.html",
    "page05-unclog-sink.html", "page06-electrical.html", "page07-toilet.html",
    "page09-hvac-system.html", "page10-roof-gut.html", "page11-lawn.html", "page12-pests.html",
    "page13-safety.html", "page14-paint.html", "page15-checklist.html", "page16-pipe.html",
    "page17-bathroom-sink.html", "page18-winterize.html", "page19-bed-bug-bites.html",
    "page19-garden-bed.html", "page20-toddler-bed.html", "page21-mattress.html",
    "search.html", "about.html", "glossary.html",
]

lines = []
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for slug in order:
    if slug in by:
        r = by[slug]
        page = slug
        http = r["http"]
        title = cell(r["title"], 70)
        h1 = cell(r["h1"], 70)
        meta = cell(r["meta"], 70) if r["meta"] else "**MALFORMED** (no `<meta` prefix)"
        schema = r["schema"]
        if r["schema_malformed"]:
            schema += " **URL BUG**"
        status = "OK" if r["status"] == "OK" else "ISSUES"
        reasons = []
        if not r["meta"]:
            reasons.append("meta")
        if r["schema_malformed"]:
            reasons.append("schema URL")
        if not r["h1"]:
            reasons.append("no H1")
        if not r["schema"] or r["schema"] == "NONE":
            reasons.append("no schema")
        status = "ISSUES: " + ", ".join(reasons) if reasons else "OK"
    else:
        r = extra.get(slug, {})
        page = slug
        http = r.get("status", 200)
        title = "Knox Demand | Every Homeowner Question, Answered"
        h1 = "Every Homeowner Question, Answered — in Plain English."
        meta = "ok (145)"
        schema = "Organization,Article **URL BUG**"
        status = "ISSUES: placeholder, not-in-SI"
    lines.append(f"| `{page}` | {http} | {title} | {h1} | {meta} | {schema} | {status} |")

open("_audit_run3/issue_table.md", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("\n".join(lines[:6]))
print("rows:", len(lines) - 2)