import json, re
from collections import Counter, defaultdict

rows = json.load(open('_live_audit_1204_fresh.json'))
si = json.load(open('_live_si.json'))['pages']
si_slugs = {e['slug'] for e in si}

print('rows', len(rows))
print('status', Counter(r['status'] for r in rows))
print('ld_invalid', sum(r.get('ld_invalid', 0) for r in rows))
print('ld_count', Counter(r.get('ld_count') for r in rows))
print('meta missing', [r['url'] for r in rows if not r.get('meta_desc')])
print('h1 != 1', [(r['url'], r.get('h1_count'), r.get('h1')) for r in rows if r.get('h1_count') != 1])
print('url bugs', [(r['url'], r.get('ld_types')) for r in rows if r.get('url_bugs')])
print('not in SI', [r['url'] for r in rows if not r['in_si']])
print('ld types', Counter(tuple(r.get('ld_types') or []) for r in rows))

# meta lengths
mlens = [(r['url'], len(r.get('meta_desc') or '')) for r in rows if r.get('meta_desc')]
print('meta len min/median/max', min(x[1] for x in mlens), sorted(x[1] for x in mlens)[len(mlens)//2], max(x[1] for x in mlens))
print('meta <120', sum(1 for u,l in mlens if l < 120), '150-160', sum(1 for u,l in mlens if 150 <= l <= 160), '>160', sum(1 for u,l in mlens if l > 160))

# duplicate titles
t = defaultdict(list)
for r in rows:
    t[r.get('title')].append(r['url'])
dups = {k: v for k, v in t.items() if len(v) > 1}
print('unique titles', len(t), 'dup groups', len(dups), 'pages in dup groups', sum(len(v) for v in dups.values()))
for k, v in sorted(dups.items(), key=lambda x: -len(x[1]))[:15]:
    print(len(v), '|', k, '|', v[:3])