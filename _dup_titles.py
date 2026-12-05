import json
from collections import Counter

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
rows = list(D.values())
titles = [r.get('title') for r in rows if r.get('title')]
c = Counter(titles)
dups = {t: n for t, n in c.items() if n > 1}
print('pages with title:', len(titles))
print('unique titles:', len(c))
print('duplicate title groups:', len(dups))
print('pages in duplicate groups:', sum(dups.values()))
print('top 10:')
for t, n in sorted(dups.items(), key=lambda x: -x[1])[:10]:
    print(n, '|', t[:120])
print('titles length > 60:', sum(1 for t in titles if len(t) > 60))
print('titles length < 50:', sum(1 for t in titles if len(t) < 50))