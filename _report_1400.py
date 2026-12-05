import json, csv, re

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
rows = []
for p, r in D.items():
    rows.append(r)

def schema(r):
    return ', '.join(r.get('schema_types') or []) or 'NONE'

print('TOTAL', len(rows))
print('200', sum(1 for r in rows if r.get('http') == 200))
print('NOINDEX', sum(1 for r in rows if r.get('noindex_header')))
print('NO_CANON', sum(1 for r in rows if r.get('no_canonical')))
print('BAD_JSONLD', sum(1 for r in rows if r.get('bad_jsonld_host')))
print('META_MALFORMED', sum(1 for r in rows if r.get('meta_status') == 'MALFORMED_TAG'))
print('NO_H1', [r['page'] for r in rows if r.get('h1_count') == 0])
print('META_SHORT', sum(1 for r in rows if r.get('meta_short')))
print('\nBAD JSONLD PAGES:')
for r in rows:
    if r.get('bad_jsonld_host'):
        print(' ', r['page'], r.get('http'), schema(r), '| meta:', r.get('meta_status'))
print('\nEXTRAS (non-SI):')
for p in ['search.html','about.html','glossary.html','page08-electrical.html','page500-story-home-journey.html.html','page501-story-home-fixes-planting.html.html','sitemap.xml','robots.txt']:
    r = D.get(p, {})
    print(' ', p, r.get('http'), 'bytes', r.get('bytes'), 'ctype', r.get('content_type'), 'title', (r.get('title') or '')[:60], 'h1', (r.get('h1') or '')[:50], 'schema', schema(r), 'issues', r.get('issues'))

print('\n=== 29 FLAGGED ROWS ===')
print('Page | HTTP | Title | H1 | Meta | Schema | Status')
for r in sorted(rows, key=lambda x: str(x.get('page'))):
    if not r.get('issues'):
        continue
    meta = 'OK %d' % r.get('meta_len', 0) if r.get('meta_status') == 'OK' else (r.get('meta_status') or 'MISSING')
    status = 'ISSUES: ' + ', '.join(r.get('issues') or [])
    print(' | '.join(str(x) for x in [r['page'], r.get('http'), r.get('title'), r.get('h1'), meta, schema(r), status]))

print('\n=== SANITY: sitemap/robots head ===')
for p in ['sitemap.xml', 'robots.txt', 'about.html']:
    r = D.get(p, {})
    print('====', p, r.get('http'), r.get('bytes'), r.get('content_type'))
    body = r.get('body') if 'body' in r else None
    # JSON doesn't store body; show title/h1 only
    print('  title:', (r.get('title') or '')[:100])
    print('  h1:', (r.get('h1') or '')[:100])