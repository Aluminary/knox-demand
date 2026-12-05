import csv, json
from collections import Counter

rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idxslugs = {p['slug'] for p in idx}
real = [r for r in rows if r['slug'] in idxslugs]

hc = Counter(r['h1'] for r in real)
dups = {h: n for h, n in hc.items() if n > 1}
print('unique H1s:', len(hc), 'pages with dup H1:', sum(dups.values()), 'groups:', len(dups))
print('top H1 dup groups:', sorted(dups.items(), key=lambda x: -x[1])[:6])

for slug in ['page23_hvac-furnace-repair.html', 'page25_hvac-boiler-repair.html', 'page01-afford.html', 'page04-hvac-filter.html', 'page100_appliances-appliance-repairs-near-me.html']:
    r = next((x for x in rows if x['slug'] == slug), None)
    if r:
        print('\n', slug, '| idx' if slug in idxslugs else '| NOT-INDEXED')
        print('  title:', r['title'][:100])
        print('  h1   :', r['h1'][:100])
        print('  meta :', r['meta'][:100])
        print('  ld   :', r['ld_types'], 'badurl', r['ld_bad_url'])
