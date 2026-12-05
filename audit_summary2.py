import csv, json, collections, re

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idx_slugs = {p['slug'] for p in idx}
hp_title = 'Knox Demand | Every Homeowner Question, Answered'
hp_h1 = 'Every Homeowner Question,Answered — in Plain English.'

indexed = [r for r in rows if r['indexed'] == 'True']
unindexed = [r for r in rows if r['indexed'] == 'False']
soft = [r for r in rows if r['title'] == hp_title and r['h1'] == hp_h1 and r['page'] != '/index.html']

print('INDEXED:', len(indexed))
print('  missing meta:', sum(1 for r in indexed if not r['meta']))
print('  missing h1:', sum(1 for r in indexed if not r['h1']))
print('  no schema:', sum(1 for r in indexed if r['schema_blocks'] == '0'))
print('  non-200:', sum(1 for r in indexed if r['status'] != '200'))
print('  homepage-content:', sum(1 for r in indexed if r['title'] == hp_title and r['h1'] == hp_h1))
print('  unique titles:', len({r['title'] for r in indexed}), 'of', len(indexed))
tc = collections.Counter(r['title'] for r in indexed)
dups = {t: n for t, n in tc.items() if n > 1}
print('  duplicate title groups:', len(dups), 'pages in them:', sum(dups.values()))
print('  top indexed duplicate groups:')
for t, n in sorted(dups.items(), key=lambda x: -x[1])[:15]:
    print(f'    {n:3d}  {t[:100]}')

print('\nUNINDEXED:', len(unindexed))
print('  homepage-content (soft 404):', sum(1 for r in unindexed if r['title'] == hp_title and r['h1'] == hp_h1))
print('  search.html:', [(r['page'], r['title'][:60], r['h1'], r['schema_types']) for r in unindexed if r['page'] == '/search.html'])
print('  other non-homepage unindexed:', [(r['page'], r['title'][:60]) for r in unindexed if not (r['title'] == hp_title and r['h1'] == hp_h1) and r['page'] != '/search.html'][:20])
print('  snapshots:', [r['page'] for r in unindexed if re.search(r'/(live_|probe_live)', r['page'])])
print('  about/glossary/home/site-deployment:', [r['page'] for r in unindexed if r['page'] in ('/about.html','/glossary.html','/home.html','/site-deployment.html')])

print('\nALL HOMEPAGE-CONTENT ROWS:', sum(1 for r in rows if r['title'] == hp_title and r['h1'] == hp_h1))
print('  including index:', any(r['page'] == '/index.html' for r in rows if r['title'] == hp_title and r['h1'] == hp_h1))

print('\nSOFT 404 REAL PAGE FILES (excl snapshots/utility):')
real_soft = [r for r in soft if not re.search(r'/(live_|probe_live)', r['page'])]
print('  count:', len(real_soft))
print('  first 10:', [r['page'] for r in real_soft[:10]])
print('  last 10:', [r['page'] for r in real_soft[-10:]])

print('\nMETA MISSING (indexed):')
for r in indexed:
    if not r['meta']:
        print(' ', r['page'], '|', r['title'][:80])

print('\nSCHEMA TYPES (indexed):')
for k, n in collections.Counter(r['schema_types'] for r in indexed).most_common():
    print(f'  {n:4d}  {k}')

print('\nSCHEMA TYPES (unindexed):')
for k, n in collections.Counter(r['schema_types'] for r in unindexed).most_common():
    print(f'  {n:4d}  {k}')
