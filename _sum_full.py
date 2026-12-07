import csv, json, collections, os

rows = list(csv.DictReader(open('audit_5cd66aa1_full.csv', newline='', encoding='utf-8-sig')))
print('rows:', len(rows))
print('http:', collections.Counter(r['http'] for r in rows))

print('\n--- title 50-60 ---')
for r in rows:
    if 50 <= int(r['tlen']) <= 60:
        print(r['slug'], r['tlen'], r['title'][:80])
print('\n--- desc 150-160 ---')
for r in rows:
    if 150 <= int(r['dlen']) <= 160:
        print(r['slug'], r['dlen'], r['desc'][:80])

print('\n--- generic homepage (excl index) ---')
gen = [r for r in rows if r.get('title','').startswith('Knox Demand | Every Homeowner Question') and r['slug'] != 'index.html']
for r in gen:
    print(r['slug'], r['tlen'], r['dlen'], r['ld_types'], r['sha'])
print('count', len(gen))

print('\n--- search.html ---')
r = next(x for x in rows if x['slug'] == 'search.html')
print({k: r[k] for k in ('slug','http','title','tlen','h1n','dlen','desc','ld_types','canon')})

print('\n--- h1 != 1 ---')
for r in rows:
    if r['h1n'] != '1':
        print(r['slug'], r['h1n'], repr(r['h1'][:80]))

print('\n--- duplicate bodies ---')
byhash = collections.defaultdict(list)
for r in rows:
    byhash[r['sha']].append(r['slug'])
dups = {h:v for h,v in byhash.items() if len(v)>1}
print('groups:', len(dups), 'pages:', sum(len(v) for v in dups.values()))
for h,v in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:20]:
    print(len(v), v[:8])

print('\n--- ld types ---')
print(collections.Counter(r['ld_types'] for r in rows))
print('\n--- canonical ---')
print('has canon:', sum(1 for r in rows if r['canon']))
print('\n--- bytes ---')
print('min', min(int(r['bytes']) for r in rows), 'max', max(int(r['bytes']) for r in rows))
