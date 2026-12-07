import csv, json, os
from collections import Counter
p = '_audit_5cd66aa1_fresh_202612052345.csv'
rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
print('rows', len(rows))
print('http', Counter(r['http'] for r in rows))
print('in_si', Counter(r['in_si'] for r in rows))
print('has issues', sum(1 for r in rows if r['issues'] and r['issues'] != 'OK'))
print('status values', Counter(r['status'] for r in rows).most_common(20))
print()
print('--- no meta ---')
for r in rows:
    if 'no meta' in r['status']:
        print(r['path'], '|', r['title'], '| len', r['meta_len'])
print('--- title>60 ---')
for r in rows:
    if '>60' in r['status']:
        print(r['path'], r['title_len'], r['title'])
print('--- no H1 / multi H1 ---')
for r in rows:
    if 'H1' in r['status'] and 'noindex' not in r['status']:
        print(r['path'], 'h1_count', r['h1_count'], '|', r['status'])
print('--- soft404 ---')
for r in rows:
    if 'soft 404' in r['status']:
        print(r['path'], r['title'][:80], '| bytes', r['bytes'])
print('--- schema issues ---')
for r in rows:
    if 'JSON-LD' in r['status']:
        print(r['path'], r['schema'], r['status'])
print('--- not in SI ---')
for r in rows:
    if r['in_si'] == 'False':
        print(r['path'], '|', r['status'])
print('--- pages with OK status only (excl noindex) ---')
ok = [r for r in rows if r['status'] == 'OK']
print(len(ok))
print('--- meta length extremes ---')
print('min', min(int(r['meta_len']) for r in rows if r['meta']))
print('max', max(int(r['meta_len']) for r in rows if r['meta']))
print('title min/max', min(int(r['title_len']) for r in rows if r['title']), max(int(r['title_len']) for r in rows if r['title']))