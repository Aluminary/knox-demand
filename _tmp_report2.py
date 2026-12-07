import csv, json, collections, subprocess

rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh_20261206.csv", encoding="utf-8-sig")))
probs = [r for r in rows if r["status"] != "OK"]
si = json.loads(subprocess.run(
    ["curl", "-sS", "https://5cd66aa1.knox-demand.pages.dev/search-index.json"],
    capture_output=True, text=True).stdout)["pages"]


def esc(s, n=90):
    s = (s or "").replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def schema(r):
    s = f"{r['ld_valid']} valid"
    if int(r["ld_bad"] or 0):
        s += f", {r['ld_bad']} invalid"
    if r["ld_types"]:
        s += f" ({r['ld_types'].replace('; ', ', ')})"
    if "malformed JSON-LD host" in r["status"]:
        s += " [bad host]"
    return s


out = []
out.append("# Knox Demand — SEO audit: preview 5cd66aa1\n")
out.append("**URL:** https://5cd66aa1.knox-demand.pages.dev  ")
out.append("**Run:** 2026-12-06 ~15:45 ET  ")
out.append(f"**Scope:** {len(rows)} URLs (692 live search-index slugs + 8 core pages not in the index)\n")
out.append("## Summary\n")
out.append("| Check | Result |")
out.append("|---|---|")
out.append(f"| URLs audited | {len(rows)} |")
out.append(f"| HTTP 200 | {sum(1 for r in rows if r['http'] == '200')}/{len(rows)} |")
out.append(f"| Content checks pass | {len(rows)-len(probs)}/{len(rows)} |")
out.append(f"| Pages with issues | {len(probs)} |")
out.append(f"| Soft 404 (200 homepage body) | {sum(1 for r in rows if 'soft 404' in r['status'])} |")
out.append(f"| Missing meta description | {sum(1 for r in rows if 'no meta description' in r['status'])} |")
out.append(f"| Malformed JSON-LD host | {sum(1 for r in rows if 'malformed JSON-LD host' in r['status'])} |")
out.append(f"| Not in search-index.json | {sum(1 for r in rows if 'not in search-index' in r['status'])} |")
out.append(f"| Site-wide `X-Robots-Tag: noindex` | 700/700 |")
out.append("")
out.append("## Pages with issues (29)\n")
out.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
out.append("|---|---|---|---|---|---|---|")
for r in probs:
    h1 = f"{r['h1_count']}: {esc(r['h1'], 55)}" if r["h1"] else str(r["h1_count"])
    meta = f"{r['meta_len']} chars" if r["meta"] else "**MISSING**"
    out.append(f"| {r['path']} | {r['http']} | {esc(r['title'], 85)} | {h1} | {meta} | {schema(r)} | {r['status'].replace('|', '/')} |")
out.append("")
out.append("## Search-index coverage\n")
out.append(f"- Entries: {len(si)}; unique slugs: {len({p['slug'] for p in si})}; duplicate slugs: {len(si)-len({p['slug'] for p in si})}.")
out.append("- All 692 indexed slugs return 200 and real page content (none is a soft 404).")
out.append("- 8 real site pages are absent from `search-index.json`: `/about`, `/browse`, `/glossary`, `/page08-electrical`, `/page500-story-home-journey`, `/page501-story-home-fixes-planting`, `/privacy`, `/search`.")
out.append(f"- Descriptions: {sum(1 for p in si if p.get('description'))}/{len(si)} populated; {sum(1 for p in si if not p.get('description'))} entries have an empty description.")
out.append("")
out.append("## Additional findings (not per-row status)\n")
titles = collections.Counter(r["title"] for r in rows)
dup_pages = sum(n for t, n in titles.items() if n > 1)
out.append(f"- **Duplicate titles:** {dup_pages}/{len(rows)} pages share a title with at least one other page ({sum(1 for t, n in titles.items() if n > 1)} groups; largest: 40x `Home Hvac Repair — Knox Demand Guide`). This is the mass-generated `page100+` template.")
out.append("- The 15 missing meta descriptions are caused by a broken tag: the `<meta ` prefix is stripped, leaving `name=\"description\" ... />` as text (confirmed on `/page12-pests`). `/page04-hvac-filter` and `/page18-winterize` are clean controls.")
out.append("- 25 pages carry `https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/...` inside JSON-LD `@id`/`url` — a stale deploy host doubled. This breaks the schema URL, not the JSON syntax.")
out.append("- This deployment is a **noindex preview**: every response sends `X-Robots-Tag: noindex`, and `/robots.txt`, `/sitemap.xml`, `/style.css` return the homepage HTML. It is not the indexable production site.")
out.append("")
out.append("## Full data\n")
out.append("- `_audit_5cd66aa1_fresh_20261206.csv` — all 700 rows (path, HTTP, title, meta, H1, schema, canonical, X-Robots-Tag, status).")
open("SEO_AUDIT_2026-12-06_5cd66aa1_fresh.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("wrote", len("\n".join(out)), "bytes;", len(probs), "problem rows")