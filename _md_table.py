import json

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
rows = list(D.values())

def short(s, n=70):
    s = (s or '').replace(' | ', ' / ').replace('\n', ' ')
    return s if len(s) <= n else s[:n-1] + '…'

def schema(r):
    return ', '.join(r.get('schema_types') or []) or 'NONE'

def meta(r):
    if r.get('meta_status') == 'OK':
        return 'OK %d' % r.get('meta_len', 0)
    if r.get('meta_status') == 'MALFORMED_TAG':
        return 'MALFORMED (no <meta>)'
    return r.get('meta_status') or 'MISSING'

flagged = [r for r in rows if r.get('issues')]
print('FLAGGED', len(flagged))
print()
print('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
print('|---|---|---|---|---|---|---|')
for r in sorted(flagged, key=lambda x: str(x['page'])):
    print('| %s | %s | %s | %s | %s | %s | %s |' % (
        r['page'], r.get('http'), short(r.get('title'), 80), short(r.get('h1'), 80),
        meta(r), schema(r), '<br>'.join(r.get('issues') or [])))

print('\nCLEAN', len(rows) - len(flagged))
print('NO SCHEMA', sum(1 for r in rows if not r.get('schema_types')))
print('META MALFORMED', sum(1 for r in rows if r.get('meta_status') == 'MALFORMED_TAG'))
print('META MISSING', sum(1 for r in rows if r.get('meta_status') == 'MISSING'))
print('META SHORT', sum(1 for r in rows if r.get('meta_short')))
print('NO H1', sum(1 for r in rows if r.get('h1_count') == 0))
print('MULTI H1', sum(1 for r in rows if (r.get('h1_count') or 0) > 1))
print('BAD JSONLD', sum(1 for r in rows if r.get('bad_jsonld_host')))
print('NO CANON', sum(1 for r in rows if r.get('no_canonical')))
print('NOINDEX', sum(1 for r in rows if r.get('noindex_header')))