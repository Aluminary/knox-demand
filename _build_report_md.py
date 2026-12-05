import json

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
rows = list(D.values())
soft404 = {'about.html', 'glossary.html', 'page08-electrical.html',
           'page500-story-home-journey.html.html', 'page501-story-home-fixes-planting.html.html',
           'sitemap.xml', 'robots.txt'}
curated = {p['slug'] for p in json.load(open('search-index.json', encoding='utf-8'))['pages']}

def short(s, n=90):
    s = (s or '').replace(' | ', ' / ').replace('\n', ' ').replace('|', '/')
    return s if len(s) <= n else s[:n-1] + '…'

def schema(r):
    return ', '.join(r.get('schema_types') or []) or 'NONE'

def meta(r):
    if r.get('meta_status') == 'OK':
        return 'OK %d' % r.get('meta_len', 0)
    if r.get('meta_status') == 'MALFORMED_TAG':
        return 'MALFORMED (no <meta>)'
    return r.get('meta_status') or 'MISSING'

def status(r):
    parts = list(r.get('issues') or [])
    if r['page'] in soft404:
        parts.append('SOFT_404 (homepage HTML)')
    return '; '.join(parts) or 'PASS'

flagged = sorted([r for r in rows if r.get('issues')], key=lambda x: str(x['page']))
table_a = [r for r in flagged if r['page'] in curated]
table_b = [r for r in flagged if r['page'] not in curated]

lines = []
lines.append('# Knox Demand SEO Audit — 2026-12-04 14:00 ET')
lines.append('')
lines.append('**URL audited:** https://5cd66aa1.knox-demand.pages.dev  ')
lines.append('**Scope:** all 692 slugs in `search-index.json` plus 8 utility/non-indexed URLs (`/search`, about, glossary, page08, two story pages, `/sitemap.xml`, `/robots.txt`) = **700 URLs**.  ')
lines.append('**Method:** live HTTP fetch per slug with redirect tracking; parsed `<title>`, meta description, all H1s, all JSON-LD blocks, canonical/og:url, and `X-Robots-Tag`; compared slugs/descriptions to `search-index.json`.')
lines.append('')
lines.append('## Bottom line')
lines.append('')
lines.append('- **HTTP 200: 700/700** final status. 693 URLs 308-redirect from `.html` to the extensionless URL; all final 200. However, 7 URLs return the **homepage HTML with 200** (soft 404s): about, glossary, page08, page500, page501, `/sitemap.xml`, `/robots.txt`. Unknown paths also return the homepage 200.')
lines.append('- **Site-wide blocking:** every response (700/700) carries `X-Robots-Tag: noindex`, and **0/700 have a canonical tag**. The site is not indexable as deployed.')
lines.append('- **Meta descriptions:** 685/700 have a valid `<meta name="description">`; **15 have a malformed tag** — the HTML contains `name="description" ...>` but is missing the opening `<meta`, so parsers see no description. 251 additional valid descriptions are under 120 characters.')
lines.append('- **JSON-LD:** 0 parse errors. Types: 674 `Article` (Article-only), 17 `FAQPage` (FAQPage-only), 8 `Organization` + `Article`, 1 `SearchPage`. **25 pages contain a malformed host** `https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/...` in their JSON-LD URLs.')
lines.append('- **H1:** 699/700 have exactly one H1; `/search` has none.')
lines.append('- **Search index:** 692 entries, 692 unique slugs, all 692 return 200, 0 missing local files. But only **21/692 entries have a description**; 671 are empty. Six real HTML files are not in the index: about, glossary, search, page08, page500, page501.')
lines.append('')
lines.append('## Pages with issues (29)')
lines.append('')
lines.append('### A. Curated content pages (21)')
lines.append('')
lines.append('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
lines.append('|---|---|---|---|---|---|---|')
for r in table_a:
    lines.append('| %s | %s | %s | %s | %s | %s | %s |' % (
        r['page'], r.get('http'), short(r.get('title')), short(r.get('h1'), 80),
        meta(r), schema(r), status(r)))
lines.append('')
lines.append('### B. Non-indexed / utility URLs (8)')
lines.append('')
lines.append('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
lines.append('|---|---|---|---|---|---|---|')
for r in table_b:
    lines.append('| %s | %s | %s | %s | %s | %s | %s |' % (
        r['page'], r.get('http'), short(r.get('title')), short(r.get('h1'), 80),
        meta(r), schema(r), status(r)))
lines.append('')
lines.append('## Search-index coverage')
lines.append('')
lines.append('| Check | Result |')
lines.append('|---|---|')
lines.append('| Entries | 692 |')
lines.append('| Unique slugs | 692 (0 duplicates) |')
lines.append('| Indexed slugs returning HTTP 200 | 692/692 |')
lines.append('| Missing local files for index slugs | 0 |')
lines.append('| Entries with non-empty description | 21 / 692 |')
lines.append('| Entries with empty description | 671 / 692 |')
lines.append('| Real HTML files not in index | 6: about.html, glossary.html, search.html, page08-electrical.html, page500-story-home-journey.html.html, page501-story-home-fixes-planting.html.html |')
lines.append('| Of those, soft 404s (homepage HTML) | 5: about, glossary, page08, page500, page501 |')
lines.append('')
lines.append('`/sitemap.xml` and `/robots.txt` return 200 `text/html` homepage HTML, not XML/text. `/nonexistent-xyz.html` also returns the homepage 200, confirming a catch-all fallback.')
lines.append('')
lines.append('## Additional SEO notes (not in the requested columns)')
lines.append('')
lines.append('- 670 of 692 indexed pages are bulk templates at ~608–799 characters; only 75 unique titles exist across 692 pages. 53 duplicate-title groups cover 670 pages. This is the main content/quality risk behind the clean per-page checks.')
lines.append('- 0/700 canonical tags and 0/700 `og:url`; local repo templates have canonicals, so the live build is missing head-template output.')
lines.append('- **Deployment note:** `https://knox-demand.pages.dev` currently serves a different build (page01 has a valid meta and no `noindex`; page23 H1 is `23 hvac furnace repair`). The 5cd66aa1 build audited here is a separate/preview deployment. Re-run this audit against the production URL before deploying.')
lines.append('')
lines.append('## Files')
lines.append('')
lines.append('- Full 700-row CSV: `_audit_2026-12-04_1400.csv` (Page, HTTP, Title, H1, Meta, Schema, Status + lengths/final URL/issues).')
lines.append('- Raw JSON: `_audit_2026-12-04_1400.json`.')
lines.append('')

open('SEO_AUDIT_2026-12-04_1400.md', 'w', encoding='utf-8').write('\n'.join(lines))
print('wrote', len('\n'.join(lines)), 'chars')
print('table_a', len(table_a), 'table_b', len(table_b))