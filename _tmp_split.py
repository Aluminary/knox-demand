import csv
rows = list(csv.DictReader(open('_audit_2026-12-04_1445.csv', encoding='utf-8')))
si = set(__import__('json').load(open('search-index.json', encoding='utf-8'))['pages'][i]['slug'] for i in range(692))
extras = [r for r in rows if r['Page'] not in si]
print('SI rows:', sum(1 for r in rows if r['Page'] in si))
print('SI pass:', sum(1 for r in rows if r['Page'] in si and r['Status'] == 'PASS'))
print('SI flagged:', sum(1 for r in rows if r['Page'] in si and r['Status'] != 'PASS'))
print('extras:', len(extras))
print('extras pass:', sum(1 for r in extras if r['Status'] == 'PASS'))
print('extras flagged:', [(r['Page'], r['Status']) for r in extras])