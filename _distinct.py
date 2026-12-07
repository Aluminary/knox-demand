import csv, collections
rows = list(csv.DictReader(open('audit_5cd66aa1_full.csv', newline='', encoding='utf-8-sig')))
shas = [r.get('sha') for r in rows if r.get('sha')]
print('rows:', len(rows), 'distinct bodies:', len(set(shas)))
print('pages in duplicate groups:', sum(1 for r in rows if r.get('sha') in {h for h,c in collections.Counter(shas).items() if c>1}))
print('max group:', max(collections.Counter(shas).values()))
