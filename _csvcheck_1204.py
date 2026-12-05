import csv
rows = list(csv.DictReader(open('_seo_audit_1204.csv', encoding='utf-8')))
print('rows', len(rows))
print('non-OK', sum(1 for r in rows if r['Status'] != 'OK'))
print('unique pages', len({r['Page'] for r in rows}))
print('--- first 5 ---')
for r in rows[:5]:
    print(r['Page'], r['HTTP'], r['Status'][:80])
print('--- non-OK ---')
for r in rows:
    if r['Status'] != 'OK':
        print(r['Page'], '|', r['Status'])