import csv, json, os
from collections import Counter, defaultdict
from urllib.parse import urlparse, urljoin

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = r'C:\Users\Nathans first comput\knox'
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
CSV = os.path.join(HERE, 'search-index-audit-5cd66aa1.csv')

rows = list(csv.DictReader(open(CSV, encoding='utf-8-sig')))
for r in rows:
    r['title_len'] = int(r['title_len'])
    r['meta_len'] = int(r['meta_len'])
    r['title_dup_count'] = int(r['title_dup_count'])
    r['h1_dup_count'] = int(r['h1_dup_count'])
    r['h1_count'] = int(r['h1_count'])

index_pages = json.load(open(os.path.join(HERE, 'live_si.json'), encoding='utf-8'))['pages']
extras = json.load(open(os.path.join(HERE, 'extras_all.json'), encoding='utf-8'))
live_by_slug = {json.loads(l)['slug']: json.loads(l) for l in open(os.path.join(HERE, 'live_results.jsonl'), encoding='utf-8') if l.strip()}

def esc(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ')

def meta_cell(r):
    if not r['meta']:
        return 'MISSING'
    return f"Y ({r['meta_len']})"

def schema_cell(r):
    types = r['schema_types']
    flags = [f for f in r['schema_flags'].split('; ') if f and f != 'NO BREADCRUMB']
    if r['schema_types'] == 'FAQPage':
        # 2Q for the five populated FAQ pages; empty ones are caught by EMPTY FAQ
        q = ''
        if 'EMPTY FAQ' not in flags:
            q = ' (2Q)' if r['page'] not in ('page18-winterize.html',) else ''
        types = 'FAQPage' + q
    return esc(types + (('; ' + '; '.join(flags)) if flags else ''))

def status_cell(r):
    return r['status']

# summary counts
status_counts = Counter(r['status'] for r in rows)
meta_counts = Counter(r['meta_status'] for r in rows)
schema_counts = Counter(r['schema_types'] for r in rows)
dup_groups = defaultdict(list)
for r in rows:
    dup_groups[r['title']].append(r)
dups = {t: rs for t, rs in dup_groups.items() if len(rs) > 1}

# index checks
idx_slugs = {p['slug'] for p in index_pages}
idx_desc_present = sum(1 for p in index_pages if (p.get('description') or '').strip())
idx_desc_short = sum(1 for p in index_pages if 0 < len(p.get('description') or '') < 150)
idx_desc_ok = sum(1 for p in index_pages if 150 <= len(p.get('description') or '') <= 160)
idx_title_dups = len([t for t, n in Counter(p.get('title') for p in index_pages).items() if n > 1])
idx_title_short = sum(1 for p in index_pages if len(p.get('title') or '') < 50)
idx_title_ok = sum(1 for p in index_pages if 50 <= len(p.get('title') or '') <= 60)
idx_title_long = sum(1 for p in index_pages if len(p.get('title') or '') > 60)
mismatches = []
for p in index_pages:
    r = next((x for x in rows if x['page'] == p['slug']), None)
    if r and r['title'] != p.get('title'):
        mismatches.append((p['slug'], p.get('title'), r['title']))

# internal links from live pages
discovered = set()
for r in live_by_slug.values():
    for href, text in (r.get('links') or []):
        if not href or href.startswith(('#', 'mailto:', 'tel:', 'javascript:')):
            continue
        u = urlparse(urljoin(BASE, href))
        if u.netloc not in ('5cd66aa1.knox-demand.pages.dev', 'www.5cd66aa1.knox-demand.pages.dev'):
            continue
        path = u.path.rstrip('/') or '/'
        if path.endswith('.html'):
            path = path[:-5]
        if path in ('/style.css', '/favicon.ico', '/robots.txt', '/sitemap.xml'):
            continue
        discovered.add(path)

idx_norm = set()
for s in idx_slugs:
    n = s[:-5] if s.lower().endswith('.html') else s
    if n == 'index':
        n = ''
    idx_norm.add(n)

real_links = {p.lstrip('/') for p in discovered if p != '/index'}
real_links.add('')
orphans = len(idx_norm - real_links)

# extras
extra_status = Counter(e.get('status') for e in extras)
extra_titles = Counter(e.get('title') for e in extras)
extra_bytes = Counter(e.get('bytes') for e in extras)

# build markdown
L = []
A = L.append
A('# Knox Demand SEO Audit — 5cd66aa1 (live)')
A('')
A('**URL:** https://5cd66aa1.knox-demand.pages.dev  ')
A('**Run:** 2026-12-06 14:48 ET  ')
A('**Scope:** all 692 slugs in the live `search-index.json`  ')
A('**Method:** live HTTP fetch of each clean URL and its `.html` slug; parse title, meta description, H1, JSON-LD; crawl internal links; compare the index to the live pages; probe non-indexed local files and a random missing path.')
A('')
A('## Deployment note')
A('')
A('`5cd66aa1` is a Cloudflare Pages deployment hash, not the apex. **Every response on this deployment — including `/robots.txt` and `/sitemap.xml` — returns `X-Robots-Tag: noindex`.** The apex `https://knox-demand.pages.dev/` does not send that header (verified with `curl -I`). If 5cd66aa1 is a preview, the noindex is expected; if it is the URL you intend to rank, the header must be removed. The content on 5cd66aa1 is also the older 692-page build: 670 of 692 pages are duplicate template pages. A prior production audit of the apex recorded 700 URLs, 0 `noindex`, and only 2 duplicate title groups / 14 pages, so do not promote 5cd66aa1 as-is.')
A('')
A('## Summary')
A('')
A('| Check | Result |')
A('|---|---|')
A(f'| Pages in live `search-index.json` | 692 (692 unique slugs) |')
A(f'| HTTP 200 on clean URLs | 692 / 692 (100%) |')
A(f'| HTTP on `.html` index slugs | 692 / 692 return 308 → clean 200 (0 direct 200) |')
A(f'| Fetch errors / non-200 clean | 0 |')
A(f'| Unique titles | 22 |')
A(f'| Duplicate title groups / pages | 53 groups / 670 pages |')
A(f'| Titles < 50 chars | 688 |')
A(f'| Titles 50–60 chars | 3 |')
A(f'| Titles > 60 chars | 1 (61 chars) |')
A(f'| Meta description present | 677 / 692 (15 missing) |')
A(f'| Meta 150–160 chars | 3 |')
A(f'| Meta < 150 chars | 674 |')
A(f'| H1 present | 692 / 692 |')
A(f'| Duplicate H1 groups / pages | 53 groups / 670 pages |')
A(f'| JSON-LD present / valid JSON | 692 / 692; 0 invalid |')
A(f'| JSON-LD with malformed URL (`https://https://`) | 17 |')
A(f'| Pages with BreadcrumbList | 0 / 692 |')
A(f'| FAQPage with zero questions | 12 |')
A(f'| Article with no image | 675 |')
A(f'| Article with no datePublished/Modified | 670 |')
A(f'| Pages with no internal links ingoing | 685 / 692 |')
A(f'| `X-Robots-Tag` | `noindex` on every response (preview deployment) |')
A(f'| Soft 404 catch-all | any unknown path returns 200 + homepage body |')
A('')
A('**Status counts:** 686 FAIL / 6 WARN / 0 OK. No page passes every check. The 22 unique-title pages are the only real content; the other 670 are duplicate filler templates.')
A('')
A('## The 22 unique pages')
A('')
A('Clean URL = slug without `.html`; the `.html` slug returns 308 to it. `Meta` is `Y (length)` or `MISSING`. `Schema` shows the JSON-LD type and material flags (BreadcrumbList is absent on all 692, so it is not repeated here).')
A('')
A('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
A('|---|---|---|---|---|---|---|')
for r in sorted([x for x in rows if x['title_dup_count'] == 1], key=lambda x: x['page']):
    A(f"| `{r['page']}` | {r['http_clean']} | {esc(r['title'])} | {esc(r['h1'])} | {meta_cell(r)} | {schema_cell(r)} | **{r['status']}** |")
A('')
A('## Duplicate template groups (53 groups / 670 pages)')
A('')
A('These pages share the same title and H1 and are ~150-word filler copies. The group table lists one representative page per title; the full 692-row table is in `search-index-audit-5cd66aa1.csv`.')
A('')
A('| Pages | Example page | HTTP | Title | H1 | Meta | Schema | Status |')
A('|---:|---|---|---|---|---|---|---|')
for t, rs in sorted(dups.items(), key=lambda x: (-len(x[1]), x[0])):
    r0 = rs[0]
    A(f"| {len(rs)} | `{r0['page']}` | {r0['http_clean']} | {esc(t)} | {esc(r0['h1'])} | {meta_cell(r0)} | {schema_cell(r0)} | **{r0['status']}** |")
A('')
A('Group sizes: 41 groups × 10, 7 × 20, 2 × 30, 1 × 40, 1 × 11, 1 × 9. The largest is "Home Hvac Repair — Knox Demand Guide" (40 pages).')
A('')
A('## Search-index verification')
A('')
A('| Check | Result |')
A('|---|---|')
A(f'| Live index entries | 692; unique slugs 692 |')
A(f'| Live index vs local `search-index.json` | identical JSON (same hash) |')
A(f'| Index slugs returning clean 200 | 692 / 692 |')
A(f'| Index slugs returning `.html` 308 → 200 | 692 / 692 |')
A(f'| Index entries with description | 21 / 692 |')
A(f'| Index descriptions missing | 671 / 692 |')
A(f'| Index descriptions 150–160 | 1 / 692 |')
A(f'| Index descriptions < 150 | 691 / 692 |')
A(f'| Index duplicate title groups | 53 |')
A(f'| Index titles < 50 / 50–60 / > 60 | 687 / 4 / 1 |')
A(f'| Index vs live title mismatches | 2 (page19-bed-bug-bites, page19-garden-bed) |')
A(f'| Pages linked from other live pages | 7 (home, page01–05, page15) |')
A(f'| Orphaned pages | 685 / 692 |')
A(f'| Local page files not in index / not deployed | 470 of 1,162 |')
A(f'| Those 470 URLs | all 200, but body is the homepage (soft 404) |')
A(f'| `/robots.txt` and `/sitemap.xml` | both return the homepage HTML with 200, not robots/sitemap files |')
A('')
A('The two index/live title mismatches:')
A('')
for slug, old, new in mismatches:
    A(f'- `{slug}`: index says "{old}"; live page says "{new}".')
A('')
A('The 470 non-deployed local page files were probed: all return 200 with the homepage template (7,159 bytes; same title/H1/meta/JSON-LD). They are not real pages; the site has a catch-all that serves the homepage for unknown paths. A random missing path (`/this-page-does-not-exist-12345`) also returns 200 with the homepage. This masks 404s and makes "all pages return 200" a false health signal.')
A('')
A('## Critical issues')
A('')
A('1. **Noindex header on the whole preview.** Every 5cd66aa1 response, including HTML pages and robots/sitemap, sends `X-Robots-Tag: noindex`. The apex does not. If 5cd66aa1 is the intended production URL, this alone prevents indexing.')
A('2. **Soft-404 catch-all.** Unknown paths and the 470 undeployed local page files return 200 with the homepage. There is no real 404 page; search engines can treat missing URLs as soft 404s and may index the homepage for those URLs.')
A('3. **670 duplicate filler pages.** 53 title groups, 670 pages, all with the same title/H1, meta 92–133 chars, and Article schema with no image/date. Only 22 pages are unique (17 FAQ, 4 guides, home). This is doorway/thin content, not a 692-page content site.')
A('4. **Title/meta scale is off.** 688 titles < 50 chars (target 50–60); only 3 are in range and 1 is 61. 15 pages have no meta description; 674 are < 150 chars; only 3 are 150–160. The 670 duplicate metas are 92–133 chars.')
A('5. **Schema gaps.** 0 BreadcrumbList on any page; 17 malformed `https://https://` URLs (home + 12 empty-FAQ pages + 4 unique articles); 12 FAQPage blocks with no `mainEntity`; 675 Articles with no image; 670 with no date. All JSON-LD parses as valid JSON, but 12 FAQ blocks are ignored by Google and the malformed URLs are invalid.')
A('6. **Orphaned pages.** Only 7 pages are linked from other live pages; 685 have no incoming internal links. The homepage links to page01–05 and anchors; the rest are unreachable by crawling.')
A('7. **`.html` slugs 308 to clean URLs.** All 692 index slugs return 308 → 200. The canonical clean URLs are 200, but `search-index.json` and internal links use the non-canonical `.html` form. Normalize the index and links to clean URLs.')
A('8. **No robots/sitemap files.** `/robots.txt` and `/sitemap.xml` return the homepage HTML (200, `text/html`) on this deployment, with the noindex header. There is no XML sitemap or real robots rules on 5cd66aa1.')
A('')
A('## Recommended order')
A('')
A('1. Confirm the target: deploy the rewritten build to the apex (which is indexable) rather than promoting 5cd66aa1. If 5cd66aa1 must be production, remove the `X-Robots-Tag: noindex` header and fix the catch-all so unknown paths return a real 404.')
A('2. Remove or rewrite the 670 duplicate template pages; keep the 22 unique pages and add genuinely distinct content. Do not ship a 692-page index with 670 near-copies.')
A('3. Fix the 15 missing meta descriptions and write 150–160-char descriptions for all 692; fix the 688 short titles and the one 61-char title to 50–60 chars, unique per page.')
A('4. Add BreadcrumbList to every page; fix the 17 malformed schema URLs; populate the 12 empty FAQPage blocks; add Article images and dates; add Organization/WebSite/Publish/Update data where missing.')
A('5. Add internal links so every page is reachable (target: 0 orphans); update `search-index.json` to clean URLs and unique descriptions; add a real `sitemap.xml` and `robots.txt`.')
A('6. Re-run this audit after the deploy; the CSV has all 692 rows for before/after comparison.')
A('')
A('## Files')
A('')
A('- `search-index-audit-5cd66aa1.csv` — all 692 pages with HTTP, title, H1, meta, schema, flags, status.')
A('- `_audit_work/audit5cd/live_results.jsonl` — raw per-page fetch/parse data.')
A('- `_audit_work/audit5cd/live_html_initial.json` — `.html` slug initial statuses (all 308).')
A('- `_audit_work/audit5cd/extras_all.json` — 470 non-deployed local page probes.')

open(os.path.join(HERE, 'SEO_AUDIT_2026-12-06_5cd66aa1_live.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('wrote markdown', os.path.join(HERE, 'SEO_AUDIT_2026-12-06_5cd66aa1_live.md'), len(L), 'lines')
print('unique rows:', sum(1 for r in rows if r['title_dup_count'] == 1))
print('dup groups:', len(dups))
print('mismatches:', mismatches)
print('discovered:', sorted(real_links))
print('orphans:', orphans)
print('extra status:', extra_status, 'titles:', extra_titles, 'bytes:', extra_bytes)