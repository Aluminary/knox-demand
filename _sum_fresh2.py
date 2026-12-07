import csv, json, re, os
from collections import Counter
rows = list(csv.DictReader(open('_audit_5cd66aa1_fresh_202612052345.csv', encoding='utf-8-sig')))
print('rows', len(rows))
print('schema sample:')
for r in rows[:5]:
    print(' ', r['path'], '|', r['schema'])
print()
print('schema type distribution:')
types = Counter()
for r in rows:
    s = r['schema']
    m = re.search(r'; (.+)$', s)
    if m:
        for t in m.group(1).split(', '):
            types[t] += 1
    else:
        types['NONE'] += 1
for k, v in types.most_common(20):
    print(f'  {v:4}  {k}')
print()
print('specific rows:')
for r in rows:
    if r['path'] in ('/', '/about', '/search', '/page20-toddler-bed', '/page01-afford', '/page04-hvac-filter', '/page99_repair-service-repair-services'):
        print(r['path'], '|', r['http'], '| in_si', r['in_si'], '|', r['title'], '| H1:', r['h1'][:60], '| meta_len', r['meta_len'], '| schema', r['schema'], '| status', r['status'])
print()
# content vs SI
d = json.load(open('si.json'))
slugs = {p['slug'] for p in d['pages']}
content = sorted(f for f in os.listdir('content') if f.endswith('.html'))
scratch = {'dummy_check.html', 'live_home.html', 'live_p01.html', 'live_p03.html', 'live_p19.html', 'live_page01.html'}
real = [c for c in content if c not in scratch]
print('content html total', len(content), 'real', len(real))
print('content not in SI:', [c for c in real if c not in slugs])
print('SI not in content:', [s for s in slugs if s not in set(real) and s != 'index.html'][:20], 'count', len([s for s in slugs if s not in set(real) and s != 'index.html']))