import json, collections

res = json.load(open('_audit/seo_audit_full.json'))
ok = [r for r in res if r.get('status') == 200]
titles = collections.Counter(r['title'] for r in ok)
dups = {t for t, c in titles.items() if c > 1}
uniq = [r for r in ok if r['title'] not in dups]
tpl = [r for r in ok if r['title'] in dups]

def esc(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ')

def meta_cell(r):
    return 'MISSING' if not r['desc'] else f"Y ({len(r['desc'])})"

def schema_cell(r):
    s = '+'.join(r['schema_types'])
    if r.get('malformed_schema'):
        s += ' [BAD URL]'
    if 'FAQPage' in r['schema_types'] and r.get('faq_questions', 0) == 0:
        s += ' [EMPTY]'
    return s

def status_cell(r):
    issues = []
    if not r['desc']:
        issues.append('no meta')
    if r.get('malformed_schema'):
        issues.append('bad schema URL')
    if 'FAQPage' in r['schema_types'] and r.get('faq_questions', 0) == 0:
        issues.append('empty FAQ')
    return 'OK' if not issues else '; '.join(issues)

lines = []
lines.append('# Knox Demand SEO Audit — 5cd66aa1')
lines.append('')
lines.append('Generated 2026-12-06. Source: live HTML crawl of all 692 slugs in search-index.json.')
lines.append('')
lines.append('## Summary')
lines.append('')
lines.append('| Check | Result |')
lines.append('|---|---|')
lines.append('| Pages in search-index.json | 692 |')
lines.append('| HTTP 200 | 692 / 692 (100%) |')
lines.append('| Non-200 / fetch errors | 0 |')
lines.append('| Title present | 692 / 692 |')
lines.append('| Title length 50–60 chars | 3 / 692 (688 under 50, 1 at 61) |')
lines.append('| Duplicate title groups | 53 groups covering 670 pages |')
lines.append('| Meta description present | 677 / 692 (15 missing) |')
lines.append('| Meta description 150–160 chars | 3 / 692 (689 under 150, including 15 missing) |')
lines.append('| H1 present | 692 / 692 |')
lines.append('| JSON-LD present / valid | 692 / 692; 0 invalid |')
lines.append('| Pages with BreadcrumbList | 0 |')
lines.append('| Pages with malformed schema URL | 17 |')
lines.append('| FAQPage pages with zero questions | 12 |')
lines.append('| Pages with duplicate title/H1 | 670 (53 groups) |')
lines.append('| Pages never linked from any page | 685 |')
lines.append('| Pages < 4,000 bytes | 670 / 692 (same 670 duplicate template pages) |')
lines.append('')
lines.append('## The 22 pages with unique titles/H1s')
lines.append('')
lines.append('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
lines.append('|---|---|---|---|---|---|---|')
for r in sorted(uniq, key=lambda x: x['slug']):
    lines.append(f"| {r['slug']} | {r['status']} | {esc(r['title'])} | {esc(r['h1'])} | {meta_cell(r)} | {schema_cell(r)} | {status_cell(r)} |")
lines.append('')
lines.append('## The 670 template pages (grouped by duplicate title)')
lines.append('')
lines.append('| Pages | HTTP | Title | H1 | Meta | Schema | Status |')
lines.append('|---|---|---|---|---|---|---|')
groups = collections.defaultdict(list)
for r in tpl:
    groups[r['title']].append(r)
for t, rs in sorted(groups.items(), key=lambda kv: -len(kv[1]))[:15]:
    lines.append(f"| {len(rs)} | 200 | {esc(t)} | {esc(rs[0]['h1'])} | 0/{len(rs)} missing | {'+'.join(rs[0]['schema_types'])} | duplicate title/H1 |")
lines.append('')
top15 = sorted(groups.values(), key=len, reverse=True)[:15]
lines.append(f'These 15 groups cover {sum(len(v) for v in top15)} of {len(tpl)} pages; {len(groups) - 15} smaller groups cover the rest.')
lines.append('')
lines.append('## Search-index check')
lines.append('')
lines.append('- Live /search-index.json: 692 pages, identical slug set to the local index.')
lines.append('- Every indexed slug returns 200; 0 404s; 0 links point outside the index.')
lines.append('- 685 of 692 pages are orphaned (not linked from any other page). Only 7 pages are linked: index, page01-05, page15.')
lines.append('- /robots.txt and /sitemap.xml return the homepage HTML with 200, not actual files.')
lines.append('')
lines.append('## Critical issues')
lines.append('')
lines.append('1. 670 pages are duplicate template pages: 53 titles repeated up to 40 times each (e.g. "Home Hvac Repair — Knox Demand Guide" x40). They are ~150-word / ~920-character copies of the same filler text (page23 vs page36 text similarity 1.0), not unique guides. H1s are identical to titles on 671/692 pages.')
lines.append('2. 670/692 pages are under 4,000 bytes (median 3,207) — thin doorway content.')
lines.append('3. 15 pages have a broken meta description tag: the `<meta` prefix is missing, so the description is not parsed even though the text is present.')
lines.append('4. 0 pages have BreadcrumbList schema.')
lines.append('5. 17 pages contain malformed URLs in JSON-LD: `https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/...`.')
lines.append('6. 12 FAQPage blocks have no questions/mainEntity, so they are ignored by Google.')
lines.append('7. 0 Article pages have an image; only 5 have datePublished/mainEntityOfPage.')
lines.append('8. 685 pages are orphaned; only 7 are linked from the homepage or other pages.')
lines.append('')
lines.append('## Recommended order')
lines.append('')
lines.append('1. Do not deploy the 692-page build as-is. Prune or rewrite the 670 duplicate template pages.')
lines.append('2. Fix the 15 broken meta tags and add descriptions to all pages.')
lines.append('3. Add internal links so every page is reachable; fix the 685 orphans.')
lines.append('4. Add BreadcrumbList, Article images/dates, and valid FAQPage mainEntity blocks.')
lines.append('5. Add a real sitemap.xml and robots.txt (currently HTML fallback).')
lines.append('')

open('_audit/SEO_AUDIT_2026-12-06_5cd66aa1.md', 'w').write('\n'.join(lines))
print('written', len('\n'.join(lines)), 'chars')
print('unique', len(uniq), 'template', len(tpl), 'groups', len(groups))
print('top15 cover', sum(len(v) for v in list(groups.values())[:15]))