import csv, json, collections, re

rows = list(csv.DictReader(open('live_audit.csv', newline='', encoding='utf-8-sig')))
print('rows:', len(rows))
print('http:', collections.Counter(r['http'] for r in rows))
gen = [r for r in rows if r.get('title','').startswith('Knox Demand | Every Homeowner Question') or r.get('h1','').startswith('Every Homeowner Question,')]
print('\nGENERIC HOMEPAGE:', len(gen))
for r in gen: print(' ', r['slug'], r['http'], r['tlen'], r['dlen'], r['ld_types'])

print('\nTITLE LEN dist:', collections.Counter('50-60' if 50<=int(r['tlen'])<=60 else ('<50' if int(r['tlen'])<50 else '>60') for r in rows))
print('DESC LEN dist:', collections.Counter('150-160' if 150<=int(r['dlen'])<=160 else ('<150' if int(r['dlen'])<150 else '>160') for r in rows))
print('H1 != 1:', [(r['slug'], r['h1n'], r['h1'][:60]) for r in rows if r['h1n'] != '1'])
print('\nNO CANON:', sum(1 for r in rows if not r['canon']))
print('LD types:', collections.Counter(r['ld_types'] for r in rows).most_common(15))
print('\nDUPLICATE HASHES (same body):')
byhash = collections.defaultdict(list)
for r in rows:
    if r.get('sha'): byhash[r['sha']].append(r['slug'])
dups = {h:v for h,v in byhash.items() if len(v)>1}
print('groups:', len(dups), 'pages in dup groups:', sum(len(v) for v in dups.values()))
for h,v in list(dups.items())[:15]: print(' ', len(v), v[:6])
