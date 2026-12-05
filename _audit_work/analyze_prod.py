import csv, collections
rows = list(csv.DictReader(open('_audit_work/prod_crawl.csv', encoding='utf-8')))
print('rows:', len(rows))
print('status:', collections.Counter(r['status'] for r in rows))
print('xrobots:', collections.Counter(r['xrobots'] for r in rows))
print('meta missing:', sum(1 for r in rows if not r['meta']))
print('h1 missing:', sum(1 for r in rows if r['h1_count'] == '0'))
print('multi h1:', sum(1 for r in rows if r['h1_count'] not in ('0', '1')))
print('ld bad url:', sum(1 for r in rows if r['ld_bad_url'] not in ('0', '0.0', '')))
print('canonical non-empty:', sum(1 for r in rows if r['canonical'].strip()))
print('\nmulti-h1 pages:')
for r in rows:
    if r['h1_count'] not in ('0', '1'):
        print(' ', r['slug'], '| count', r['h1_count'], '|', r['h1'][:100])
print('\nbad-url pages:')
for r in rows:
    if r['ld_bad_url'] not in ('0', '0.0', ''):
        print(' ', r['slug'], '|', r['ld_types'], '|', r['title'][:70])

titles = collections.defaultdict(list)
for r in rows: titles[r['title']].append(r['slug'])
dups = {t: s for t, s in titles.items() if len(s) > 1}
print('\nduplicate title groups:', len(dups), 'pages:', sum(len(v) for v in dups.values()))
for t, s in sorted(dups.items(), key=lambda x: -len(x[1]))[:10]:
    print(f'  {len(s)} | {t[:90]}')

metas = collections.defaultdict(list)
for r in rows:
    if r['meta']: metas[r['meta']].append(r['slug'])
mdups = {m: s for m, s in metas.items() if len(s) > 1}
print('\nduplicate meta groups:', len(mdups), 'pages:', sum(len(v) for v in mdups.values()))
for m, s in sorted(mdups.items(), key=lambda x: -len(x[1]))[:5]:
    print(f'  {len(s)} | {m[:90]}')

print('\ntitle lens:', min(len(r['title']) for r in rows), max(len(r['title']) for r in rows))
ml = [len(r['meta']) for r in rows if r['meta']]
print('meta lens:', min(ml), max(ml), 'avg', round(sum(ml)/len(ml), 1))
print('h1 lens:', min(len(r['h1']) for r in rows if r['h1']), max(len(r['h1']) for r in rows if r['h1']))
print('\ncanonical samples:', [r['canonical'] for r in rows[:5]])
