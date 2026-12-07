import csv, collections, json
rows = list(csv.DictReader(open('_audit_live_20261206.csv', encoding='utf-8-sig')))
print("rows", len(rows))
print("OK", sum(1 for r in rows if r['status'] == 'OK'))
c = collections.Counter()
for r in rows:
    for i in r['issues'].split('; '):
        if i:
            c[i] += 1
print(c)
print("\nnon-OK paths:", sum(1 for r in rows if r['status'] != 'OK'))
for r in rows:
    if r['status'] != 'OK':
        print(f"{r['path']:<55} {r['http']:>3} | {r['status']}")
