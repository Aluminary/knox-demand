import csv, os
from collections import Counter

work = r"C:\Users\Nathans first comput\knox\_audit_work"
rows = list(csv.DictReader(open(os.path.join(work, "seo_audit.csv"), encoding="utf-8")))
body = {r["Page"]: int(r["BodyChars"]) for r in csv.DictReader(open(os.path.join(work, "body_lengths.csv"), encoding="utf-8"))}
bad = [r for r in rows if r["Status"] != "OK"]

def clean(s, n=120):
    s = (s or "").replace("|", "/").replace("\n", " ").strip()
    return s if len(s) <= n else s[:n - 3] + "..."

def meta_cell(r):
    return clean(r["Meta"], 110) if r["Meta"] else "**MISSING**"

def status_cell(r):
    return f"{r['Status']} ({r['Issues']})"

lines = []
lines.append("# Knox Demand SEO Audit — 2026-12-04")
lines.append("")
lines.append("**URL audited:** https://5cd66aa1.knox-demand.pages.dev  ")
lines.append("**Scope:** all 692 slugs in live search-index.json, plus /search, about/glossary/page08/story pages, sitemap/robots, and body-length sampling.")
lines.append("")
lines.append("## Bottom line")
lines.append("")
lines.append(f"- **692/692 indexed pages return HTTP 200** (after .html -> extensionless 308). 671 pass the basic title/meta/H1/schema checks; **21 have issues**.")
lines.append("- Technical problems are concentrated in the 21 curated pages: **15 missing meta descriptions**, **17 malformed JSON-LD hosts** (`https://https://49ac77ed...`), 11 with both. No missing titles, no missing/multiple H1s, no invalid JSON-LD syntax.")
lines.append("- **The bigger problem is content:** 670 of 692 pages are under 800 characters (median 640), and only **75 unique titles/H1s** exist across 692 pages. 53 duplicate-title groups cover 670 pages. The largest group is 40 pages titled `Home Hvac Repair — Knox Demand Guide`, each only ~620-650 characters.")
lines.append("- **search-index.json covers all 692 indexed slugs** (0 duplicates, all 200), but **671/692 entries have empty descriptions**. It omits 3 page files (page08, 2 stories) and 3 utility pages (about, glossary, search).")
lines.append("- **Site-wide:** sitemap.xml and robots.txt return the homepage HTML (200 text/html), not XML/plain text. Unknown paths and 5 non-indexed content pages return the homepage with 200 (soft 404). 0/40 sampled pages have canonical or og:url. The live build is behind the repo in places (page01 meta/canonical and about/glossary exist locally but not live; JSON-LD still points at old host 49ac77ed).")
lines.append("")
lines.append("## 21 indexed pages with issues")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in sorted(bad, key=lambda x: x["Page"]):
    lines.append(f"| {r['Page']} | {r['HTTP']} | {clean(r['Title'], 90)} | {clean(r['H1'], 90)} | {meta_cell(r)} | {clean(r['Schema'], 80)} | {status_cell(r)} |")
lines.append("")
lines.append("## Content depth / thin pages")
lines.append("")
lines.append("| Group | Pages | Body chars | Notes |")
lines.append("|---|---|---|---|")
lines.append(f"| Curated (index + page01-21 + page19-garden) | 22 | 965-4,345 (median ~1,800) | The only substantive pages; 21 have technical issues, page04 is clean |")
lines.append(f"| Bulk templates | 670 | 608-799 (median 640) | Duplicate titles, empty index descriptions, ~600-800 char stubs |")
lines.append(f"| **All indexed pages** | **692** | **median 640** | 670 under 800; only 22 at/above 800 |")
lines.append("")
lines.append("Body-length distribution: 0 pages under 500; 670 under 800; 671 under 1,000; 672 under 1,500; 688 under 2,000; 689 under 3,000. Max 4,345.")
lines.append("")
lines.append("### Duplicate title groups (top 12)")
lines.append("")
lines.append("| Title | Pages | Example slugs |")
lines.append("|---|---|---|")
titles = Counter(r["Title"] for r in rows if r["Title"])
dups = {t: c for t, c in titles.items() if c > 1}
for t, c in sorted(dups.items(), key=lambda x: -x[1])[:12]:
    ex = [r["Page"] for r in rows if r["Title"] == t][:3]
    lines.append(f"| {clean(t, 80)} | {c} | {', '.join(f'`{s}`' for s in ex)} |")
lines.append("")
lines.append(f"53 duplicate-title groups cover 670 pages; 670/692 pages share a title with at least one other page.")
lines.append("")
lines.append("## Search-index coverage")
lines.append("")
lines.append("| Check | Result |")
lines.append("|---|---|")
lines.append("| Index entries | 692 |")
lines.append("| Unique slugs | 692 (0 duplicates) |")
lines.append("| Indexed slugs returning HTTP 200 | 692/692 |")
lines.append("| Missing local files for index slugs | 0 |")
lines.append("| Entries with non-empty description | 21 / 692 |")
lines.append("| Entries with empty description | 671 / 692 |")
lines.append("| page*.html files | 694 |")
lines.append("| page*.html indexed | 691 / 694 |")
lines.append("| page*.html not indexed | page08-electrical.html, page500-story-home-journey.html.html, page501-story-home-fixes-planting.html.html |")
lines.append("| Real content HTML files | 698 |")
lines.append("| Not indexed (6) | about.html, glossary.html, page08-electrical.html, page500-..., page501-..., search.html |")
lines.append("")
lines.append("### Pages that should not be 200 homepage")
lines.append("")
lines.append("| Page | HTTP | What it serves | Issue |")
lines.append("|---|---|---|---|")
for p in ["about.html", "glossary.html", "page08-electrical.html",
          "page500-story-home-journey.html.html", "page501-story-home-fixes-planting.html.html"]:
    lines.append(f"| {p} | 200 | Homepage (7,188 bytes, homepage title/H1) | Soft 404 — not built; returns 200 instead of 404/content |")
lines.append("| /search | 200 | Real search page (6,968 bytes) | No H1; SearchPage/SearchAction JSON-LD has doubled host; not in search index |")
lines.append("")
lines.append("`/nope.html` also returns the homepage with 200, confirming a catch-all SPA fallback.")
lines.append("")
lines.append("## Site-wide findings")
lines.append("")
lines.append("- **sitemap.xml** -> 200 `text/html`, 7,188 bytes, homepage title. **robots.txt** -> 200 `text/html`, homepage HTML. No valid XML sitemap or robots.txt.")
lines.append("- **Unknown paths** -> 200 homepage (`/nope.html`, `/sitemap_index.xml`, `/sitemap-index.xml` all return homepage HTML). HTTP 200 is not proof a page exists.")
lines.append("- **Canonical/og:url:** 0/40 sampled pages have either. Local repo files do have canonical tags, so the live build is missing the head template output.")
lines.append("- **Redirects:** all .html slugs 308-redirect to extensionless URLs (e.g., /page01-afford.html -> /page01-afford -> 200). Fine for users, but canonical/sitemap should use the extensionless URLs.")
lines.append("- **Stale build:** live page01 has no meta/canonical while local page01 has both; live about/glossary return homepage while local files exist; JSON-LD hardcodes old host 49ac77ed. A redeploy of the current build should clear several issues, but re-audit afterward.")
lines.append("")
lines.append("## Recommendations")
lines.append("")
lines.append("1. **Redeploy the current build** and re-run this audit; the live URL is not serving the latest repo head in places.")
lines.append("2. **Fix the template:** replace the hardcoded doubled host `https://https://49ac77ed...` with the canonical origin. Affects 17 indexed pages + /search.")
lines.append("3. **Add meta descriptions** to the 15 pages missing them (or generate them from search-index.json, which already has curated descriptions).")
lines.append("4. **Resolve the 670 thin pages:** expand each to real 1,200+ word content, or remove/noindex them. Duplicate titles alone will cause Google to ignore most of them. Fix the 53 duplicate title groups.")
lines.append("5. **Add a real sitemap.xml and robots.txt** (XML/text), and return 404 for missing paths instead of the homepage. Publish about/glossary/page08/stories or intentionally exclude them; add an H1 to /search.")
lines.append("6. **Add canonical and og:url** to the head template (0/40 sampled live).")
lines.append("7. **Backfill search-index descriptions** for the 671 bulk pages, or drop those pages from the index until they have content.")
lines.append("")
lines.append("## Files")
lines.append("")
lines.append("- Full 692-row technical audit: `_audit_work/seo_audit.csv`")
lines.append("- Body lengths: `_audit_work/body_lengths.csv`")
lines.append("- Search index snapshot: `_audit_work/search-index-live.json`")
lines.append("")

out = os.path.join(r"C:\Users\Nathans first comput\knox", "SEO_AUDIT_2026-12-04.md")
open(out, "w", encoding="utf-8").write("\n".join(lines))
print("wrote", out, len(lines), "lines")