import csv, json, collections, re, os

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
print('total rows:', len(rows))
print('http200:', sum(1 for r in rows if r['status'] == '200'))
print('non200:', [(r['page'], r['status']) for r in rows if r['status'] != '200'])
print('missing title:', sum(1 for r in rows if not r['title']))
print('missing meta:', sum(1 for r in rows if not r['meta']))
print('missing h1:', sum(1 for r in rows if not r['h1']))
print('multi h1:', sum(1 for r in rows if r['h1_count'] not in ('0', '1')))
print('no schema blocks:', sum(1 for r in rows if r['schema_blocks'] == '0'))
print('invalid jsonld:', sum(1 for r in rows if r['schema_invalid'] not in ('0', '')))
print('indexed:', sum(1 for r in rows if r['indexed'] == 'True'))
print('unindexed:', sum(1 for r in rows if r['indexed'] == 'False'))

print('\n--- missing meta ---')
for r in rows:
    if not r['meta']:
        print(r['page'], '| indexed=', r['indexed'], '| title=', r['title'][:80])

print('\n--- missing h1 ---')
for r in rows:
    if not r['h1']:
        print(r['page'], '| indexed=', r['indexed'], '| title=', r['title'][:80])

# duplicate titles
tc = collections.Counter(r['title'] for r in rows if r['title'])
dups = [(t, n) for t, n in tc.items() if n > 1]
print('\n--- duplicate titles:', len(dups), 'rows involved:', sum(n for _, n in dups), '---')
for t, n in sorted(dups, key=lambda x: -x[1])[:40]:
    print(f'{n:3d}  {t[:110]}')

# homepage duplicates
hp_title = 'Knox Demand | Every Homeowner Question, Answered'
hp_h1 = 'Every Homeowner Question,Answered — in Plain English.'
homepages = [r for r in rows if r['title'] == hp_title and r['h1'] == hp_h1]
print('\n--- exact homepage-content pages:', len(homepages), '---')
for r in homepages:
    print(' ', r['page'], '| indexed=', r['indexed'], '| schema=', r['schema_types'])

# schema type combos
print('\n--- schema type combos ---')
for k, n in collections.Counter(r['schema_types'] for r in rows).most_common(20):
    print(f'{n:4d}  {k[:140]}')

# indexed missing meta
print('\n--- indexed pages missing meta ---')
for r in rows:
    if r['indexed'] == 'True' and not r['meta']:
        print(' ', r['page'])

# lengths
tl = [len(r['title']) for r in rows if r['title']]
ml = [len(r['meta']) for r in rows if r['meta']]
print('\ntitle len: min', min(tl), 'max', max(tl), 'out10-70:', sum(1 for x in tl if not (10 <= x <= 70)))
print('meta len: min', min(ml) if ml else None, 'max', max(ml) if ml else None, 'out50-160:', sum(1 for x in ml if not (50 <= x <= 160)))

# real pages vs snapshots
snaps = [r['page'] for r in rows if re.search(r'/(live_|probe_live|dummy_check)', r['page'])]
print('\nsnapshot/debug files:', snaps)

# search index check
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
slugs = {p['slug'] for p in idx}
print('\nsearch-index pages:', len(idx), 'unique:', len(slugs))
print('indexed slugs not live:', sorted(slugs - {r['page'].lstrip('/') for r in rows})[:20])
print('live pages not indexed:', len([r for r in rows if r['indexed'] == 'False']))
print('unindexed real (excl snapshots):', len([r for r in rows if r['indexed'] == 'False' and not re.search(r'/(live_|probe_live|dummy_check)', r['page'])]))
