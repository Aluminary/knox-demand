import csv, collections, json, re

rows = list(csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8')))
print('rows:', len(rows))
print('\n=== missing meta ===')
for r in rows:
    if not r['meta']:
        print(r['slug'], '|', r['title'][:90], '| ld:', r['ld_types'], '| len:', r['title_len'])
print('\n=== ld bad url ===')
for r in rows:
    if r['ld_bad_url'] not in ('0', '0.0', ''):
        print(r['slug'], '|', r['ld_bad_url'], '| types:', r['ld_types'], '| title:', r['title'][:60])
print('\n=== ld types ===')
c = collections.Counter()
for r in rows:
    for t in r['ld_types'].split(';'):
        if t: c[t] += 1
print(c.most_common(20))
print('\n=== title len stats ===')
lens = [len(r['title']) for r in rows]
print('min', min(lens), 'max', max(lens), 'avg', round(sum(lens)/len(lens), 1))
print('title <10:', sum(1 for x in lens if x < 10), '>70:', sum(1 for x in lens if x > 70))
print('\n=== meta len (nonempty) ===')
mlens = [len(r['meta']) for r in rows if r['meta']]
print('min', min(mlens), 'max', max(mlens), 'avg', round(sum(mlens)/len(mlens), 1))
print('meta <50:', sum(1 for x in mlens if x < 50), '>160:', sum(1 for x in mlens if x > 160))
print('\n=== h1 len ===')
hlens = [len(r['h1']) for r in rows if r['h1']]
print('min', min(hlens), 'max', max(hlens), 'avg', round(sum(hlens)/len(hlens), 1))
print('h1 <10:', sum(1 for x in hlens if x < 10))
print('\n=== canonical samples ===')
print(collections.Counter(r['canonical'][:120] for r in rows).most_common(5))
print('\n=== og desc missing:', sum(1 for r in rows if not r['og_desc']))
print('\n=== status/final oddities ===')
print(collections.Counter(r['final'].replace('https://5cd66aa1.knox-demand.pages.dev', '') for r in rows).most_common(10))
