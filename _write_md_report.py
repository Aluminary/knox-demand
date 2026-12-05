import csv, json
rows = list(csv.DictReader(open('SEO_AUDIT_2026-12-04_cron.csv', encoding='utf-8')))
fails = [r for r in rows if r['status'] != 'OK']
indexed_fails = [r for r in fails if r['in_search_index'] == 'yes']
non_fails = [r for r in fails if r['in_search_index'] == 'no']

def esc(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ')

def meta_cell(r):
    return 'missing' if r['meta_len'] == '0' else f"{r['meta_len']} chars"

def schema_cell(r):
    types = r['ld_types'] or 'none'
    bad = f"; bad host x{r['bad_host']}" if r['bad_host'] != '0' else ''
    return f"{types}{bad}"

lines = []
lines.append('# Knox Demand SEO Audit — 2026-12-04')
lines.append('')
lines.append('Site: https://5cd66aa1.knox-demand.pages.dev (Cloudflare Pages preview deployment)')
lines.append('Scope: 704 content HTML files; 692 in search-index.json; 702 crawlable canonical URLs + 2 broken double-.html filenames.')
lines.append('')
lines.append('## Summary')
lines.append('')
lines.append('| Check | Result |')
lines.append('|---|---|')
lines.append('| Indexed pages | 692 |')
lines.append('| HTTP 200 at canonical URL | 692/692 |')
lines.append('| .html URLs direct HTTP | 0/692 (all 308 to extensionless) |')
lines.append('| Title present, 10–65 chars | 692/692 |')
lines.append('| Meta description present | 677/692 (15 missing) |')
lines.append('| Exactly one H1 | 692/692 |')
lines.append('| JSON-LD parses | 704/704 |')
lines.append('| JSON-LD has malformed absolute URL | 29/704 |')
lines.append('| Basic per-page checks pass | 671/704 |')
lines.append('| Pages failing any basic check | 33 |')
lines.append('| Search-index slug coverage | 692/692 indexed pages; 12 content files not indexed |')
lines.append('')
lines.append('## A. Indexed pages that fail a basic check (21)')
lines.append('')
lines.append('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
lines.append('|---|---|---|---|---|---|---|')
for r in indexed_fails:
    lines.append(f"| {r['page']} | {r['http']} | {esc(r['title'])} | {r['h1_count']} | {meta_cell(r)} | {esc(schema_cell(r))} | {esc(r['status'])} |")
lines.append('')
lines.append('## B. Content files not in search-index.json (12)')
lines.append('')
lines.append('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
lines.append('|---|---|---|---|---|---|---|')
dups = 'about.html, glossary.html, page08-electrical.html, page500-story-home-journey.html.html, page501-story-home-fixes-planting.html.html, dummy_check.html, live_home.html, live_p01.html, live_p03.html, live_p19.html, live_page01.html'
lines.append(f"| {dups} | 200 | Knox Demand | Every Homeowner Question, Answered | 1 | 145 | Organization, Article; bad host x4 | Exact homepage copy x11; not in search index |")
lines.append("| search.html | 200 | Search — Knox Demand | 0 | 84 | SearchPage; bad host x2 | No H1; not in search index |")
lines.append('')
lines.append('## Search-index verification')
lines.append('')
lines.append('| Check | Result |')
lines.append('|---|---|')
lines.append('| Slugs in search-index.json | 692 |')
lines.append('| Slugs resolving 200 at canonical URL | 692/692 (all via 308 from .html to extensionless) |')
lines.append('| .html URLs returning 200 directly | 0/692 |')
lines.append('| Extensionless canonical URLs returning 200 | 691/692; index.html 308 to / |')
lines.append('| Content files not referenced | 12 (11 exact homepage copies + search.html) |')
lines.append('| Search-index title mismatches vs live | 2 (page19-bed-bug-bites, page19-garden-bed) |')
lines.append('| Search-index meta mismatches vs live | 4 (minor wording; page04, page19-bed, page20, page21) |')
lines.append('')
lines.append('## Site-wide findings')
lines.append('')
lines.append('1. **/sitemap.xml and /robots.txt return the homepage HTML (200, text/html), not XML/text.** The real XML sitemap is `content/sitemap.xml` (695 URLs) but points at the old preview host `3cae537a`, includes `search.html` and the two `.html.html` broken pages, and omits `index.html`. Root `sitemap.xml`/`robots.txt` in the repo are 7,188-byte copies of the homepage.')
lines.append('2. **11 URLs are byte-identical to the homepage (7,159 bytes)** and are live at 200: `about`, `about.html`, `glossary`, `glossary.html`, `page08-electrical(.html)`, `page500…html.html`, `page501…html.html`, `dummy_check`, `live_home`, `live_p01`, `live_p03`, `live_p19`, `live_page01`. They are not noindexed and not in the search index, so they are likely to be indexed as duplicate homepage content.')
lines.append('3. **Unknown paths and missing assets return 200 homepage:** `/nonexistent-12345`, `/logo.png`, `/style.css`, `/favicon.ico` all return the 7,188-byte homepage. This creates soft 404s and prevents assets from loading correctly.')
lines.append('4. **No canonical tags on any of the 704 pages.** 8 OG:url values are malformed (`https://https://49ac77ed...`). All 692 `.html` search-index URLs 308 to extensionless, but the index uses the `.html` form.')
lines.append('5. **Content quality is the largest issue:** 670/692 indexed pages share a title with another page (only 75 unique titles). 668/692 are under 150 words (median 142; max 762). 236/692 are exact visible-text duplicates in 106 groups (max 4 pages). Top title groups: “Home Hvac Repair — Knox Demand Guide” x40, “Home Home Repair” x30, “Home Home Improvement” x30, and nine titles x20 each.')
lines.append('6. **Schema coverage is thin:** 674 pages have only a top-level Article, 17 only FAQPage, 1 Organization+Article (homepage). No page has a BreadcrumbList. JSON-LD parses on all 704 pages, but 29 pages contain malformed absolute URLs (the `https://https://…` double-host bug).')
lines.append('')
lines.append('## Priority fixes')
lines.append('')
lines.append('1. Replace root `sitemap.xml` and `robots.txt` with real files; deploy `content/sitemap.xml` with the production host, 692 canonical extensionless URLs, and `index.html`; remove `search.html` and the two `.html.html` entries unless intentionally indexed.')
lines.append('2. Remove the 11 homepage-duplicate pages from the build output (or noindex them). Remove temp files `dummy_check.html`, `live_*.html`, and rename/fix the double-.html pages.')
lines.append('3. Add meta descriptions to pages 1–17; fix the malformed JSON-LD host on pages 6–21 and the homepage; add an H1 to `search.html`.')
lines.append('4. Add canonical tags (extensionless) to every page and switch `search-index.json` to extensionless slugs, or serve `.html` with 200 instead of 308.')
lines.append('5. Address content depth/duplication: consolidate the 670 duplicate-title pages, expand the 668 pages under 150 words, or noindex/remove the thin templates. Add BreadcrumbList + Organization/FAQ schema per the template.')
lines.append('6. Confirm whether the production custom domain inherits the preview `X-Robots-Tag: noindex` (automatic on Cloudflare Pages preview URLs; expected to be absent on production).')
lines.append('')
open('SEO_AUDIT_2026-12-04_cron.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('written', len(lines), 'lines')
print('indexed_fails', len(indexed_fails), 'non_fails', len(non_fails))