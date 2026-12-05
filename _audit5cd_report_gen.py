import csv, os, re
from collections import Counter

os.chdir(r"C:/Users/Nathans first comput/knox")
rows = list(csv.DictReader(open("_audit_5cd66aa1_fresh.csv", encoding="utf-8-sig")))

def clean(s, n=90):
    s = re.sub(r"\s+", " ", s or "").strip()
    return s if len(s) <= n else s[: n - 1] + "…"

def md(s):
    return (s or "").replace("|", "/").replace("\n", " ")

def status_cell(r):
    return r["status"].replace("|", "/")

# issue rows (everything not OK), issues first then path
issues = [r for r in rows if r["status"] != "OK"]
issues.sort(key=lambda r: r["path"])

# soft-404 / undeployed pages (verified live)
soft = [
    ("/about", "about.html", 7188, "456ab01a"),
    ("/browse", "browse.html", 7188, "456ab01a"),
    ("/glossary", "glossary.html", 7188, "456ab01a"),
    ("/page08-electrical", "page08-electrical.html", 7188, "456ab01a"),
    ("/page500-story-home-journey", "page500-story-home-journey.html", 7188, "456ab01a"),
    ("/page501-story-home-fixes-planting", "page501-story-home-fixes-planting.html", 7188, "456ab01a"),
]

titles = [r["title"] for r in rows if r["title"]]
metas = [int(r["meta_len"]) for r in rows]
present = [n for n in metas if n > 0]

def bucket(vals, lo, hi, lo_in=True, hi_in=True):
    n = 0
    for v in vals:
        if lo_in and v < lo:
            continue
        if hi_in and v > hi:
            continue
        n += 1
    return n

lines = []
lines.append("# SEO Audit — 5cd66aa1.knox-demand.pages.dev")
lines.append("")
lines.append("Run: 2026-12-05 ~13:55 EST | Target: 694 URLs (692 search-index slugs + /search.html + /index) | Method: live HTTP fetch + BeautifulSoup/JSON parsing.")
lines.append("")
lines.append("## Summary")
lines.append("")
lines.append("| Check | Result |")
lines.append("|---|---|")
lines.append(f"| HTTP 200 (final URL) | {sum(1 for r in rows if r['http']=='200')}/{len(rows)} |")
lines.append(f"| Pages OK (title + meta + one H1 + valid JSON-LD) | {sum(1 for r in rows if r['status']=='OK')}/{len(rows)} |")
lines.append(f"| Pages with issues | {len(issues)}/{len(rows)} |")
lines.append(f"| Titles 50–60 chars | {bucket([len(t) for t in titles],50,60)}/{len(titles)} (690 <50, 1 at 61) |")
lines.append(f"| Meta descriptions 150–160 chars | {bucket(present,150,160)}/{len(rows)} (251 <120, 425 120–149, 15 missing) |")
lines.append(f"| Exactly one H1 | {sum(1 for r in rows if r['h1_count']=='1')}/{len(rows)} (search.html has none) |")
lines.append(f"| JSON-LD blocks valid | {sum(1 for r in rows if int(r['ld_valid']) > 0 and int(r['ld_bad']) == 0)}/{len(rows)} pages; 0 invalid blocks |")
lines.append(f"| Schema types | 674 Article, 17 FAQPage, 1 SearchPage, 2 homepage Organization+Article |")
lines.append(f"| Canonical tags | 0/{len(rows)} |")
lines.append(f"| `X-Robots-Tag` | noindex on all 694 (pages.dev host default) |")
lines.append(f"| search-index slugs | 692 unique; 692/692 return 200 |")
lines.append(f"| Content pages missing from search-index | 7 (6 not deployed + search.html) |")
lines.append("")
lines.append("## Critical blockers")
lines.append("")
lines.append("1. **`X-Robots-Tag: noindex` on every page.** All 694 responses carry it, overriding the `index, follow` meta robots on 674 pages. This is the pages.dev host default; confirm the custom production domain is not noindexed before treating it as a site bug.")
lines.append("2. **No canonical tags on any page** (0/694). Every page needs exactly one canonical to the live domain.")
lines.append("3. **`/robots.txt` and `/sitemap.xml` return the 7,188-byte HTML homepage** (`text/html`) instead of XML. This blocks crawlers from discovering the sitemap/robots rules.")
lines.append("4. **6 content pages are not deployed.** Their URLs return the homepage (7,188 bytes, md5 456ab01a) with HTTP 200 — soft 404s: /about, /browse, /glossary, /page08-electrical, /page500-story-home-journey, /page501-story-home-fixes-planting.")
lines.append("5. **15 pages have no meta description** (all have og:description only); **/search.html has no H1** (meta 84 chars); **/index is a duplicate homepage alias** of / (identical body).")
lines.append("")
lines.append("## Pages with issues (17)")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in issues:
    meta = "MISSING (og:description only)" if not r["meta"] else clean(r["meta"], 120)
    h1 = "none" if r["h1_count"] == "0" else clean(r["h1"], 80)
    lines.append(f"| {r['path']} | {r['http']} | {md(clean(r['title'], 110))} | {md(h1)} | {md(meta)} | {md(clean(r['schema'], 60))} | {md(clean(status_cell(r), 120))} |")
lines.append("")
lines.append("## Soft 404s / undeployed content (6)")
lines.append("")
lines.append("| Page | HTTP | Live body | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|---|")
for path, f, n, md5 in soft:
    lines.append(f"| {path} | 200 | {n} bytes, md5 {md5} (homepage) | Knox Demand — Every Homeowner Question, Answered | 1 | 145 | 2/2 valid; Organization, Article | soft 404 — content not deployed |")
lines.append("")
lines.append("These 6 files exist in `content/` with real titles/metas (see below) but are not in the 5cd66aa1 build. `/search.html` is live and real (6,968 bytes) but is the 7th content slug missing from search-index.")
lines.append("")
lines.append("## Search-index sync")
lines.append("")
lines.append("- `search-index.json`: **692 pages, 692 unique slugs**; live file is byte-identical to local.")
lines.append("- **All 692 indexed slugs return HTTP 200** with real content (no dead/index targets).")
lines.append("- **7 content slugs are missing from the index:** `about.html`, `browse.html`, `glossary.html`, `page08-electrical.html`, `page500-story-home-journey.html`, `page501-story-home-fixes-planting.html`, `search.html`.")
lines.append("- 6 of the 7 are content-only (not deployed; live = homepage soft 404). `search.html` is live (6,968 bytes, no H1, meta 84) but excluded from the index.")
lines.append("- No indexed slug is missing a live page. The index is complete for what is deployed, but not exhaustive for the content tree.")
lines.append("")
lines.append("## Metadata length")
lines.append("")
lines.append("| Metric | <50 / <120 | 50–60 / 120–149 | >60 / 150–160 | Missing |")
lines.append("|---|---|---|---|---|")
lines.append(f"| Title | 690 | 3 | 1 | 0 |")
lines.append(f"| Meta description | 251 | 425 | 3 | 15 |")
lines.append("")
lines.append("## Schema")
lines.append("")
lines.append("- 694/694 pages have at least one valid JSON-LD block; 0 invalid blocks.")
lines.append("- 692 pages have 1 block; the homepage and /index each have 2 (Organization + Article).")
lines.append("- Types: 674 Article, 17 FAQPage, 1 SearchPage, 2 homepage Organization+Article.")
lines.append("")
lines.append("## Full page table")
lines.append("")
lines.append("| Page | HTTP | Title | H1 | Meta | Schema | Status |")
lines.append("|---|---|---|---|---|---|---|")
for r in sorted(rows, key=lambda x: x["path"]):
    meta = "MISSING" if not r["meta"] else clean(r["meta"], 120)
    h1 = "none" if r["h1_count"] == "0" else clean(r["h1"], 80)
    lines.append(f"| {r['path']} | {r['http']} | {md(clean(r['title'], 110))} | {md(h1)} | {md(meta)} | {md(clean(r['schema'], 60))} | {md(clean(status_cell(r), 120))} |")
lines.append("")
lines.append("## Data files")
lines.append("")
lines.append("- `_audit_5cd66aa1_fresh.csv` — 694-row audit (path, http, title, h1, meta, schema, status, bytes).")
lines.append("- `_seo_audit_5cd66aa1_fresh.md` — this report.")
lines.append("")

out = "\n".join(lines)
open("_seo_audit_5cd66aa1_fresh.md", "w", encoding="utf-8").write(out)
print("wrote", len(out), "chars,", len(lines), "lines")
print("issues", len(issues))
print("\nISSUE TABLE ROWS:")
for r in issues:
    print(f"{r['path']} | {r['http']} | {clean(r['title'], 60)} | {r['h1_count']} | {r['meta_len']} | {r['schema']} | {r['status']}")
