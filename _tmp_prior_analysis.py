import json, collections, os
rows = json.load(open('_live_audit_1204_fresh.json', encoding='utf-8'))
print('rows', len(rows))
print('status', collections.Counter(r.get('status') for r in rows))
print('no title', sum(1 for r in rows if not r.get('title')))
print('meta missing/empty', sum(1 for r in rows if not r.get('meta_desc')))
print('h1!=1', sum(1 for r in rows if r.get('h1_count') != 1))
print('ld types none', sum(1 for r in rows if not r.get('ld_types')))
print('ld invalid', sum(1 for r in rows if r.get('ld_invalid')))
print('url bugs', sum(1 for r in rows if r.get('url_bugs')))
print('not in si', sum(1 for r in rows if not r.get('in_si')))
print('ld count dist', collections.Counter(r.get('ld_count') for r in rows).most_common(10))
print('\n-- meta missing --')
for r in rows:
    if not r.get('meta_desc'):
        print(r['url'], '|', r['status'], '|', repr(r.get('title'))[:80], '| h1', r.get('h1_count'), '| ld', r.get('ld_types'))
print('\n-- h1 != 1 --')
for r in rows:
    if r.get('h1_count') != 1:
        print(r['url'], r['status'], 'h1_count', r.get('h1_count'), 'h1', repr(r.get('h1'))[:100], 'ld', r.get('ld_types'))
print('\n-- url bugs --')
for r in rows:
    if r.get('url_bugs'):
        print(r['url'], len(r['url_bugs']), r['url_bugs'][0][:160])
print('\n-- not in si --')
for r in rows:
    if not r.get('in_si'):
        print(r['url'], r['status'], r.get('title'))
print('\n-- ld types --')
print(collections.Counter(tuple(r.get('ld_types') or []) for r in rows).most_common(15))