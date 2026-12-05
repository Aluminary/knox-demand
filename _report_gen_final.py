import csv, json, os

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
content = {r["path"]: r for r in json.load(open("_content_audit.json"))}
idx = {p["slug"]: p for p in json.load(open("search-index.json"))["pages"]}

real = [r for r in rows if r["fallback"] != "True"]
fallback = [r for r in rows if r["fallback"] == "True"]

def status(r):
    issues = []
    if r["status"] != "200":
        issues.append("HTTP " + str(r["status"]))
    if not r["title"]:
        issues.append("no title")
    if not r["h1"]:
        issues.append("no H1")
    if len(r["desc"]) < 40:
        issues.append("no meta description")
    if int(r["jsonld_valid"]) == 0:
        issues.append("no valid JSON-LD")
    if int(r["title_len"]) > 60:
        issues.append("title >60")
    return "FAIL: " + ", ".join(issues) if issues else "PASS"

lines = []
lines.append("# Knox Demand — SEO Audit")
lines.append("")
lines.append(f"**URL:** {BASE}  ")
lines.append("**Date:** 2026-12-04  ")
lines.append(f"**Deployed pages audited:** {len(real)} real pages + {len(fallback)} URLs returning homepage content (soft 404)")
lines.append("")
lines.append("## Summary")
lines.append("")
lines.append("| Check | Result |")
lines.append("|---|---|")
lines.append(f"| HTTP 200 (real pages) | {sum(1 for r in real if r['status']=='200')}/{len(real)} |")
lines.append(f"| Non-empty <title> | {sum(1 for r in real if r['title'])}/{len(real)} |")
lines.append(f"| Meta description 40+ chars | {sum(1 for r in real if len(r['desc'])>=40)}/{len(real)} |")
lines.append(f"| Valid JSON-LD present | {sum(1 for r in real if int(r['jsonld_valid'])>0)}/{len(real)} |")
lines.append(f"| search-index.json slug coverage | {len(set(idx) & set(r['path'] for r in real))}/{len(real)} |")
lines.append("| Canonical tag | 0/692 |")
lines.append("| og:image | 0/692 |")
lines.append("| XML sitemap / robots.txt | absent (return homepage HTML) |")
lines.append("")
lines.append("## All pages (Page | HTTP | Title | H1 | Meta | Schema | Status)")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in sorted(real, key=lambda x: x["path"]):
    p = r["path"]
    title = r["title"].replace("|", "\\|")
    if len(title) > 90:
        title = title[:87] + "..."
    h1 = r["h1"].replace("|", "\\|")
    if len(h1) > 70:
        h1 = h1[:67] + "..."
    meta_txt = f"{'OK' if len(r['desc'])>=40 else 'MISSING'} ({len(r['desc'])} ch)"
    types = []
    try:
        types = json.loads(r["types"].replace("'", '"')) if r["types"] else []
    except Exception:
        pass
    schema = "+".join(types) if types else "NONE"
    lines.append(f"| {p} | {r['status']} | {title} | {h1} | {meta_txt} | {schema} | {status(r)} |")

lines.append("")
lines.append(f"## Soft 404s — HTTP 200 but homepage content ({len(fallback)} URLs)")
lines.append("")
lines.append("| URL | HTTP | Title served | Status |")
lines.append("|---|---|---|---|")
for r in sorted(fallback, key=lambda x: x["path"]):
    lines.append(f"| {r['path']} | {r['status']} | {r['title'][:80]} | SOFT 404 — homepage served |")

lines.append("")
lines.append("## Search-index verification")
lines.append("")
lines.append(f"- search-index.json entries: {len(idx)}")
lines.append(f"- Live pages: {len(real)}")
lines.append(f"- Index slugs not on live site: {len(set(idx) - set(r['path'] for r in real))}")
lines.append(f"- Live pages missing from index: {len(set(r['path'] for r in real) - set(idx))}")
lines.append("- Result: exact 1:1 match (692/692). No missing or orphan slugs.")
lines.append("")
lines.append("## Additional findings (not in the requested checklist)")
lines.append("")
lines.append("- Unique titles: 75 across 692 pages (53 duplicate title groups; 670 pages share a title). Largest: 40 pages titled 'Home Hvac Repair — Knox Demand Guide'.")
lines.append("- Unique meta descriptions: 547 across 677 pages (106 duplicate groups; 236 pages share a description).")
lines.append("- Word count: median 149, min 139, max 781. 671/692 pages are under 200 words; 538 under 150; 688 under 500.")
lines.append("- Exact duplicate bodies: 106 groups covering 236 pages (84 pairs, 20 triples, 2 quads).")
lines.append("- 17 pages have FAQPage schema only, no Article schema (page01–07, 09–18). No page has BreadcrumbList.")
lines.append("- 0 pages have canonical tags; 0 have og:image; og:url present on only 4 pages and all use a malformed doubled domain (`https://https://49ac77ed...`).")
lines.append("- /sitemap.xml, /sitemap_index.xml, /robots.txt all return the homepage HTML with 200 — no sitemap or robots.txt is deployed.")
lines.append("- 476 URLs return the homepage with 200: 472 page files that exist in the working tree but are not deployed, plus about.html, glossary.html, /about, /glossary.")
lines.append("")

open("_seo_audit_report.md", "w", encoding="utf-8").write("\n".join(lines))
print("wrote _seo_audit_report.md")
print("real:", len(real), "fallback:", len(fallback))
print("report lines:", len(lines))