import csv, json, re, collections

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idx_slugs = {p['slug'] for p in idx}

def cat(slug):
    if slug == 'index.html':
        return 'home'
    if re.match(r'^page\d{2}-', slug):
        return 'pageNN- (2-digit hyphen)'
    if re.match(r'^page\d{3}_', slug):
        return 'pageNNN_ (3-digit underscore)'
    if re.match(r'^page\d{2}_', slug):
        return 'pageNN_ (2-digit underscore)'
    if re.match(r'^page\d{2}\.html\.html$', slug):
        return 'double .html'
    return 'other/utility'

print('LIVE FILES BY CATEGORY')
c = collections.Counter(cat(r['page'].lstrip('/')) for r in rows)
for k, n in c.most_common():
    print(f'  {n:4d}  {k}')

print('\nINDEX BY CATEGORY')
c2 = collections.Counter(cat(p['slug']) for p in idx)
for k, n in c2.most_common():
    print(f'  {n:4d}  {k}')

print('\nINDEX DESCRIPTION COVERAGE BY CATEGORY')
for k in c2:
    group = [p for p in idx if cat(p['slug']) == k]
    withdesc = [p for p in group if (p.get('description') or '').strip()]
    print(f'  {k}: {len(withdesc)}/{len(group)} with description')

print('\nINDEX TITLE DUPLICATES BY CATEGORY')
for k in c2:
    group = [p for p in idx if cat(p['slug']) == k]
    tc = collections.Counter(p['title'] for p in group)
    dups = {t: n for t, n in tc.items() if n > 1}
    print(f'  {k}: unique={len(tc)}/{len(group)} dup_groups={len(dups)} pages_in_dups={sum(dups.values())}')

print('\nLIVE STATUS BY CATEGORY (indexed vs soft404 vs search)')
for k in c:
    group = [r for r in rows if cat(r['page'].lstrip('/')) == k]
    idxn = sum(1 for r in group if r['indexed'] == 'True')
    soft = sum(1 for r in group if r['title'].startswith('Knox Demand | Every Homeowner Question') and r['h1'].startswith('Every Homeowner Question'))
    search = sum(1 for r in group if r['page'] == '/search.html')
    print(f'  {k}: total={len(group)} indexed={idxn} soft404={soft} search={search} other={len(group)-idxn-soft-search}')
