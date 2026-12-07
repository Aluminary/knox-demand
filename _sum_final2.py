import csv
from collections import Counter
p = '_audit_5cd66aa1_20261205_final2.csv'
rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
print('rows', len(rows))
print('status', Counter(r.get('status') for r in rows))
print('http', Counter(r.get('http') for r in rows))
print('x_robots', Counter(r.get('x_robots') for r in rows))
print('issues', Counter(r.get('issues') for r in rows).most_common(40))
print('ld_bad', sum(1 for r in rows if r.get('ld_bad') not in ('0', '')))
print('no meta', sum(1 for r in rows if not r.get('meta')))
print('no h1', sum(1 for r in rows if not r.get('h1')))
print('no schema', sum(1 for r in rows if r.get('schema') in ('0/0 valid', '', '0 valid')))
print('canonical nonempty', sum(1 for r in rows if r.get('canonical')))
print('first issues rows:')
for r in rows:
    if r.get('issues'):
        print(r.get('path'), '|', r.get('http'), '|', r.get('title'), '|', r.get('h1'), '|', r.get('meta'), '|', r.get('schema'), '|', r.get('issues'))