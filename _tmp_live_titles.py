import csv, collections
rows = list(csv.DictReader(open('_audit_2026-12-04_1445.csv', encoding='utf-8')))
titles = collections.Counter(r['Title'] for r in rows)
print('pages:', len(rows), 'unique titles:', len(titles))
dups = [(t, c) for t, c in titles.most_common() if c > 1]
print('duplicate groups:', len(dups))
print('pages in duplicate groups:', sum(c for _, c in dups))
print('top 10:')
for t, c in titles.most_common(10):
    print(c, '|', t[:100])
print('singletons:', sum(1 for t, c in titles.items() if c == 1))