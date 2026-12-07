import csv, json, datetime

def h1_text(r):
    return (r.get('h1') or '').strip()

def meta_cell(r):
    n = int(r.get('meta_len') or 0)
    return f"{n} chars" if n else "missing"

def schema_cell(r):
    v = int(r.get('ld_valid') or 0)
    b = int(r.get('ld_bad') or 0)
    if v == 0 and b == 0:
        return "none"
    return f"OK {v}" + (f"/{v+b}" if b else "") + (f"; {r.get('schema','')}" if r.get('schema') else "")

def status_preview(r):
    parts = []
    if 'soft 404' in (r.get('issues') or ''):
        parts.append('soft 404 (homepage body)')
    if not r.get('meta') or int(r.get('meta_len') or 0) == 0:
        parts.append('no meta description')
    if int(r.get('title_len') or 0) > 60:
        parts.append(f"title {r['title_len']}>60")
    if int(r.get('h1_count') or 0) != 1:
        parts.append(f"{r['h1_count']} H1s")
    if int(r.get('ld_valid') or 0) == 0 or int(r.get('ld_bad') or 0) > 0:
        parts.append('no/invalid JSON-LD')
    if r.get('in_si') == 'False':
        parts.append('not in search-index')
    parts.append('noindex (sitewide)')
    return '; '.join(parts) if parts else 'OK content (noindex sitewide)'

def status_prod(r):
    parts = []
    if 'soft 404' in (r.get('issues') or ''):
        parts.append('soft 404 (homepage body)')
    if not r.get('meta') or int(r.get('meta_len') or 0) == 0:
        parts.append('no meta description')
    if int(r.get('title_len') or 0) > 60:
        parts.append(f"title {r['title_len']}>60")
    if int(r.get('h1_count') or 0) != 1:
        parts.append(f"{r['h1_count']} H1s")
    if int(r.get('ld_valid') or 0) == 0 or int(r.get('ld_bad') or 0) > 0:
        parts.append('no/invalid JSON-LD')
    if r.get('in_si') == 'False':
        parts.append('not in search-index')
    can = r.get('canonical') or ''
    if not can:
        parts.append('no canonical')
    elif '3cae537a' in can:
        parts.append('canonical -> old deployment 3cae537a')
    return '; '.join(parts) if parts else 'OK'

def table(rows, status_fn):
    out = ['| Page | HTTP | Title | H1 | Meta | Schema | Status |', '|---|---|---|---|---|---|---|']
    for r in rows:
        t = (r.get('title') or '').replace('|', '\\|')
        h = h1_text(r).replace('|', '\\|')
        out.append(f"| `{r['path']}` | {r.get('http','')} | {t[:160]} | {h[:120] or '—'} | {meta_cell(r)} | {schema_cell(r)} | {status_fn(r)} |")
    return '\n'.join(out)

def load(f):
    return list(csv.DictReader(open(f, encoding='utf-8-sig')))

preview = load('_audit_5cd66aa1_fresh_202612052345.csv')
prod = load('_audit_apex_fresh_202612052345.csv')

preview_bad = [r for r in preview if any(x in (r.get('status') or '') for x in ['no meta', 'title ', ' H1', 'JSON-LD', 'soft 404', 'not in search-index'])]
prod_bad = [r for r in prod if r.get('status') != 'OK']

missing_si = ['/about', '/browse', '/glossary', '/page08-electrical', '/page500-story-home-journey',
              '/page501-story-home-fixes-planting', '/privacy', '/search']

# Preview report
md = []
md.append('# Knox Demand — SEO Audit (Preview 5cd66aa1)\n')
md.append('**URL:** https://5cd66aa1.knox-demand.pages.dev  ')
md.append('**Run:** 2026-12-06 13:25 ET  ')
md.append('**Scope:** 700 URLs (700 expected pages; live search-index slugs + core pages missing from the index)  ')
md.append('**Method:** live HTTP fetch + BeautifulSoup parse (title, meta description, H1 count/text, JSON-LD validity, canonical, X-Robots-Tag)\n')
md.append('> **Important:** `5cd66aa1` is a Cloudflare preview/stale deployment, not production. Every response returns `X-Robots-Tag: noindex`, and every page is missing a canonical. The live production is the apex `https://knox-demand.pages.dev` (see the production report). This preview should not be indexed.\n')
md.append('## Summary\n')
md.append('| Check | Result |')
md.append('|---|---|')
md.append('| URLs audited | 700 |')
md.append('| HTTP 200 | 700/700 |')
md.append('| Content-check OK (excluding sitewide noindex) | 676/700 |')
md.append('| `X-Robots-Tag: noindex` | 700/700 |')
md.append('| Missing canonical | 700/700 |')
md.append('| Missing meta description | 15 |')
md.append('| Title >60 chars | 1 |')
md.append('| Missing H1 | 1 |')
md.append('| Multiple H1s | 0 |')
md.append('| Missing/invalid JSON-LD | 0 |')
md.append('| Soft 404 (200 homepage body) | 7 |')
md.append('| Not in `search-index.json` | 8 |')
md.append('| Duplicate title groups / pages | 54 / 678 |')
md.append('')
md.append('## Content issues (24 pages)\n')
md.append(table(preview_bad, status_preview))
md.append('')
md.append('## Search-index check\n')
md.append('- `search-index.json`: 692 entries represented; 8 page slugs missing.')
md.append('- Missing: ' + ', '.join(f'`{p}`' for p in missing_si) + '.')
md.append('- All 700 HTTP-200 URLs were checked; every indexed URL returns 200.')
md.append('')
md.append('## Infrastructure\n')
md.append('| URL | HTTP | Returns | Status |')
md.append('|---|---|---|---|')
md.append('| `/sitemap.xml` | 200 | Homepage HTML (7,188 bytes) | Not a sitemap |')
md.append('| `/robots.txt` | 200 | Homepage HTML (7,188 bytes) | Not robots.txt |')
md.append('| `/style.css` | 200 | Homepage HTML (7,159 bytes) | Not CSS |')
md.append('| unknown path | 200 | Homepage HTML | Soft 404 / catch-all fallback |')
md.append('| every HTML response | 200 | `X-Robots-Tag: noindex` | Site-wide noindex |')
md.append('| canonical | — | missing on all 700 | Critical for a preview |')
md.append('')
md.append('## Notes\n')
md.append('- 15 pages (page01–17 except page04) have no meta description in this build; the local source has metas, so this looks like stale-build damage.')
md.append('- `/search` is a real page but has no H1 and is missing from `search-index.json`.')
md.append('- 7 content pages (`about`, `browse`, `glossary`, `page08-electrical`, `page500-story-home-journey`, `page501-story-home-fixes-planting`, `privacy`) are not in this deployment; they return the homepage 200 via the catch-all fallback.')
md.append('- 54 duplicate-title groups / 678 pages; largest is 40x `Home Hvac Repair — Knox Demand Guide`.')
md.append('- The deployment is stale: live `/page23` is the old 3,178-byte generic page; the repo has a 7,438-byte rewrite. Deploy the latest build and re-audit.')
md.append('')
md.append('**Full data:** `_audit_5cd66aa1_fresh_202612052345.csv` (700 rows, columns: path, url, http, title, h1, meta, schema, canonical, x_robots, status, issues).')
open('SEO_AUDIT_2026-12-06_5cd66aa1.md', 'w', encoding='utf-8').write('\n'.join(md))

# Production report
md2 = []
md2.append('# Knox Demand — SEO Audit (Production apex)\n')
md2.append('**URL:** https://knox-demand.pages.dev  ')
md2.append('**Run:** 2026-12-06 13:25 ET  ')
md2.append('**Scope:** 700 URLs (live search-index slugs + core pages missing from the index)  ')
md2.append('**Method:** live HTTP fetch + BeautifulSoup parse (title, meta description, H1 count/text, JSON-LD validity, canonical, X-Robots-Tag)\n')
md2.append('> **Live production.** The apex is indexable (no `X-Robots-Tag`). The biggest issue is canonicals: 691/700 point to the old deployment `3cae537a`, 8 have none, and only `/page12-pests` points to the apex.\n')
md2.append('## Summary\n')
md2.append('| Check | Result |')
md2.append('|---|---|')
md2.append('| URLs audited | 700 |')
md2.append('| HTTP 200 | 700/700 |')
md2.append('| Content-check OK | 660/700 |')
md2.append('| `X-Robots-Tag: noindex` | 0/700 |')
md2.append('| Missing meta description | 0 |')
md2.append('| Title >60 chars | 33 |')
md2.append('| Missing H1 | 0 |')
md2.append('| Multiple H1s | 2 |')
md2.append('| Missing/invalid JSON-LD | 5 |')
md2.append('| Soft 404 (200 homepage body) | 3 |')
md2.append('| Missing canonical | 8 |')
md2.append('| Canonical to old deployment `3cae537a` | 691 |')
md2.append('| Not in `search-index.json` | 8 |')
md2.append('| Duplicate title groups / pages | 2 / 14 |')
md2.append('')
md2.append('## Content issues (40 pages)\n')
md2.append(table(prod_bad, status_prod))
md2.append('')
md2.append('## Search-index check\n')
md2.append('- `search-index.json`: 692 entries represented; 8 page slugs missing.')
md2.append('- Missing: ' + ', '.join(f'`{p}`' for p in missing_si) + '.')
md2.append('- All 700 HTTP-200 URLs were checked; every indexed URL returns 200.')
md2.append('')
md2.append('## Infrastructure\n')
md2.append('| URL | HTTP | Content-Type | Size | Status |')
md2.append('|---|---|---|---|---|')
md2.append('| `/sitemap.xml` | 200 | application/xml | 151,005 bytes | Valid XML sitemap |')
md2.append('| `/robots.txt` | 200 | text/plain | 1,539 bytes | Valid robots.txt |')
md2.append('| `/search-index.json` | 200 | application/json | 692 entries | Valid |')
md2.append('| every HTML response | 200 | text/html | — | No noindex header |')
md2.append('')
md2.append('## Notes\n')
md2.append('- 33 titles exceed 60 chars (including `/` at 63 and page500/page501/privacy at 63).')
md2.append('- 5 pages have no JSON-LD: `/about`, `/browse`, `/glossary`, `/page08-electrical`, `/page12-pests`.')
md2.append('- 3 pages are soft 404s: `/page500-story-home-journey`, `/page501-story-home-fixes-planting`, `/privacy` (they serve the homepage body).')
md2.append('- `/page02-preapproval` and `/search` have two H1s.')
md2.append('- 691/700 canonicals point to the old deployment `3cae537a`; 8 have none; 1 points to the apex. This is the biggest remaining production issue.')
md2.append('- 2 duplicate-title groups: 4x the homepage title and 10x `Home Plumbing Repair Repair — Knox Demand Guide | Knox Demand`.')
md2.append('- 8 pages are missing from `search-index.json`: the same 8 not crawled by the index.')
md2.append('')
md2.append('**Full data:** `_audit_apex_fresh_202612052345.csv` (700 rows, columns: path, url, http, title, h1, meta, schema, canonical, x_robots, status, issues).')
open('SEO_AUDIT_2026-12-06_production.md', 'w', encoding='utf-8').write('\n'.join(md2))

print('written', len(md), len(md2))
print('preview bad', len(preview_bad), 'prod bad', len(prod_bad))
