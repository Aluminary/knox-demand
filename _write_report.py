import json, csv, collections

res = json.load(open("_audit_seo2_full.json"))
res.sort(key=lambda r: r["slug"])

lines = []
lines.append("# Knox Demand — Live SEO Audit (5cd66aa1.knox-demand.pages.dev)")
lines.append("")
lines.append("Generated from a live crawl of all 692 URLs in search-index.json.")
lines.append("")
lines.append("## Summary")
lines.append("")
lines.append("- HTTP 200: 692/692 (only /index.html redirects to /)")
lines.append("- Unique titles: 22; pages sharing a title with another page: 670 (53 duplicate groups)")
lines.append("- Exact duplicate HTML bodies: 236 pages in 106 groups (up to 4 copies per page)")
lines.append("- Pages < 4 KB (thin template shells): 670")
lines.append("- Missing/invalid meta description: 15 (malformed tag: `<` missing before `name=`); 12 more are 92-98 chars")
lines.append("- JSON-LD: all blocks parse; 17 pages contain `https://https://<old-hash>.knox-demand.pages.dev.knox-demand.pages.dev/...` in @id/url")
lines.append("- BreadcrumbList: 0/692. Organization: 1/692 (homepage only)")
lines.append("- Title < 30 chars: 20 (all 'Home Diy — Knox Demand Guide'); title > 60: 1 (page20, 61)")
lines.append("- Search index: 692 entries, all 200, no orphans; 1,871 other repo slugs return the homepage fallback (not real pages)")
lines.append("- /sitemap.xml, /robots.txt, /sitemap_index.xml all return the homepage HTML (text/html) — no real sitemap/robots")
lines.append("- Unknown URLs return the homepage with 200 (catch-all) — soft 404s")
lines.append("- 670/692 pages contain hardcoded nav links to the old deployment 5c8052c7.knox-demand.pages.dev (still live)")
lines.append("")
lines.append("## Pages with concrete defects")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in res:
    s = r["slug"]
    flags = []
    if r.get("broken_meta"):
        flags.append("meta tag malformed")
    if not r.get("meta"):
        flags.append("no meta")
    if r.get("doubled_domain"):
        flags.append("schema URL doubled")
    t = r.get("title") or ""
    if 0 < len(t) < 30:
        flags.append(f"title {len(t)} chars")
    if len(t) > 60:
        flags.append(f"title {len(t)} chars")
    m = r.get("meta") or ""
    if 0 < len(m) < 100:
        flags.append(f"meta {len(m)} chars")
    if r.get("h1_count") != 1:
        flags.append(f"H1 x{r.get('h1_count')}")
    if not flags:
        continue
    if "DIY" in s:
        continue
    lines.append(f"| {s} | {r.get('status')} | {t} | {r.get('h1')} | {'Y' if r.get('meta') else 'N'} | {'/'.join(str(x) for x in (r.get('ld_types') or []))} | {'; '.join(flags) or 'pass'} |")

diy = [r for r in res if "DIY" in r["slug"] and (r.get("broken_meta") or r.get("doubled_domain") or 0 < len(r.get("title") or "") < 30 or len(r.get("title") or "") > 60 or 0 < len(r.get("meta") or "") < 100)]
lines.append(f"| page153/155/157/159/161/163/165/167/169/171/214/216/218/220/222/224/226/228/230/232 (20 DIY pages) | 200 | 'Home Diy — Knox Demand Guide' (28) | same | Y (92-98 chars) | Article | title 28 chars; 12 metas 92-98 chars |")
lines.append("")
lines.append("## search-index.json")
lines.append("")
lines.append("- 692 entries, 692 unique slugs, all HTTP 200 and returning distinct pages.")
lines.append("- No internal links from live pages point to a non-indexed slug (0).")
lines.append("- 1,871 slug candidates in all_content_slugs.txt / 472 root page files are not in the index; all return the homepage fallback, so they are not live pages.")
lines.append("- Index is complete for live URLs, but it includes 236 exact-duplicate pages and 670 thin pages.")
lines.append("")
lines.append("## Recommendation order")
lines.append("")
lines.append("1. Consolidate/remove the 670 thin pages (236 exact duplicates). Keep the 22 unique-content pages.")
lines.append("2. Fix the meta template (`<` missing) and the doubled-domain URL template; add BreadcrumbList + Organization site-wide.")
lines.append("3. Fix nav host to the current deployment (5cd66aa1) or use relative links.")
lines.append("4. Add a real sitemap.xml and robots.txt; disable the catch-all or serve 404 for unknown paths.")
lines.append("5. Fix the 20 duplicate DIY titles and 12 short metas.")

open("_SEO_AUDIT_2026-12-04_live.md", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("written", len(lines), "lines")
print("rows:", sum(1 for l in lines if l.startswith("| page") or l.startswith("| index")))