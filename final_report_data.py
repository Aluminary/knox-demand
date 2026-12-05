import csv, json, collections, re

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
by_slug = {p['slug']: p for p in idx}
hp_title = 'Knox Demand | Every Homeowner Question, Answered'
hp_h1 = 'Every Homeowner Question,Answered — in Plain English.'

indexed = [r for r in rows if r['indexed'] == 'True']
unindexed = [r for r in rows if r['indexed'] == 'False']
soft = [r for r in unindexed if r['title'] == hp_title and r['h1'] == hp_h1]
search = [r for r in unindexed if r['page'] == '/search.html']
bad_url = [r for r in rows if str(r['schema_bad_url']) not in ('0', '')]
bad_url_idx = [r for r in bad_url if r['indexed'] == 'True']
bad_url_un = [r for r in bad_url if r['indexed'] == 'False']
no_meta = [r for r in rows if not r['meta']]
no_h1 = [r for r in rows if not r['h1']]

print('TOTAL', len(rows))
print('INDEXED', len(indexed), 'UNINDEXED', len(unindexed))
print('SOFT404_UNINDEXED', len(soft), 'SEARCH', len(search))
print('BAD_URL_TOTAL', len(bad_url), 'INDEXED', len(bad_url_idx), 'UNINDEXED', len(bad_url_un))
print('NO_META', len(no_meta), 'NO_H1', len(no_h1))
print('INDEXED_NO_META', len([r for r in indexed if not r['meta']]))
print('INDEXED_BAD_URL', len(bad_url_idx))
print('UNINDEXED_BAD_URL', len(bad_url_un))
print('SOFT_BAD_URL', len([r for r in soft if str(r['schema_bad_url']) not in ('0','')]))

print('\nINDEXED PAGES WITH MALFORMED JSON-LD URL:')
for r in bad_url_idx:
    print(' ', r['page'], '| meta=', bool(r['meta']), '|', r['title'][:80])

print('\nINDEXED MISSING META:')
for r in indexed:
    if not r['meta']:
        print(' ', r['page'], '| bad_url=', str(r['schema_bad_url']) not in ('0',''), '|', r['title'][:80])

print('\nSCHEMA TYPES INDEXED:')
for k, n in collections.Counter(r['schema_types'] for r in indexed).most_common():
    print(f'  {n:4d}  {k}')

print('\nSCHEMA TYPES UNINDEXED:')
for k, n in collections.Counter(r['schema_types'] for r in unindexed).most_common():
    print(f'  {n:4d}  {k}')

print('\nDUPLICATE TITLES (indexed):')
tc = collections.Counter(r['title'] for r in indexed)
dups = {t: n for t, n in tc.items() if n > 1}
print(' groups:', len(dups), 'pages:', sum(dups.values()), 'unique titles:', len(tc))
for t, n in sorted(dups.items(), key=lambda x: -x[1])[:20]:
    print(f'  {n:3d}  {t[:110]}')

# index vs live title/description mismatches
mismatch_title = []
mismatch_desc = []
for r in indexed:
    p = by_slug.get(r['page'].lstrip('/'))
    if not p:
        continue
    if r['title'].strip() != p.get('title', '').strip():
        mismatch_title.append((r['page'], r['title'][:80], p.get('title', '')[:80]))
    if r['meta'].strip() != (p.get('description', '') or '').strip():
        mismatch_desc.append((r['page'], len(r['meta']), len(p.get('description') or '')))
print('\nINDEX vs LIVE title mismatches:', len(mismatch_title))
for x in mismatch_title[:10]:
    print('  ', x)
print('INDEX vs LIVE meta mismatches (incl. missing live meta):', len(mismatch_desc))
for x in mismatch_desc[:10]:
    print('  ', x)

print('\nSOFT404 REAL PAGES (excl snapshots):')
real_soft = [r for r in soft if not re.search(r'/(live_|probe_live)', r['page'])]
print(' count:', len(real_soft))
print(' with snapshots:', len(soft) - len(real_soft))
print(' utility pages:', [r['page'] for r in real_soft if r['page'] in ('/about.html','/glossary.html','/home.html','/site-deployment.html')])
print(' page08:', '/page08-electrical.html' in [r['page'] for r in real_soft])
print(' page91-99 count:', len([r for r in real_soft if re.match(r'^/page(9[1-9])_', r['page'])]))
print(' page100+ count:', len([r for r in real_soft if re.match(r'^/page(1\d\d|2\d\d|3\d\d|4\d\d|500)_', r['page'])]))

print('\nALL PAGES BY CATEGORY:')
print('  indexed + good:', len([r for r in indexed if r['meta'] and r['h1'] and r['schema_blocks'] != '0' and str(r['schema_bad_url']) in ('0','')]))
print('  indexed + missing meta:', len([r for r in indexed if not r['meta']]))
print('  indexed + bad schema url:', len(bad_url_idx))
print('  unindexed soft404:', len(soft))
print('  unindexed search:', len(search))
