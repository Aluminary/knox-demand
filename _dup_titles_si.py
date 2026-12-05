import json
from collections import Counter

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
si = {p['slug'] for p in json.load(open('search-index.json', encoding='utf-8'))['pages']}
rows = [r for r in D.values() if r['page'] in si]
titles = [r.get('title') for r in rows if r.get('title')]
c = Counter(titles)
dups = {t: n for t, n in c.items() if n > 1}
print('SI pages:', len(rows))
print('unique titles:', len(c))
print('duplicate groups:', len(dups))
print('pages in duplicate groups:', sum(dups.values()))
print('top:')
for t, n in sorted(dups.items(), key=lambda x: -x[1])[:8]:
    print(n, '|', t[:100])