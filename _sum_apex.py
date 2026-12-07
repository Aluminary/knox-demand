import csv, re
from collections import Counter
rows = list(csv.DictReader(open('_audit_apex_fresh_202612052345.csv', encoding='utf-8-sig')))
print('rows', len(rows))
print('http', Counter(r['http'] for r in rows))
print('noindex', sum(1 for r in rows if 'noindex' in r['status']))
print('non-OK', sum(1 for r in rows if r['status'] != 'OK'))
print('no meta', sum(1 for r in rows if 'no meta' in r['status']))
print('title>60', sum(1 for r in rows if '>60' in r['status']))
print('no H1', sum(1 for r in rows if 'no H1' in r['status']))
print('multi H1', sum(1 for r in rows if 'H1s' in r['status']))
print('no schema', sum(1 for r in rows if 'no valid JSON-LD' in r['status']))
print('soft404', sum(1 for r in rows if 'soft 404' in r['status']))
print('canonical missing', sum(1 for r in rows if not r['canonical']))
print('in_si false', sum(1 for r in rows if r['in_si'] == 'False'))
print('canonical hosts:')
c = Counter()
for r in rows:
    if not r['canonical']:
        c['(none)'] += 1
    elif '3cae537a' in r['canonical']:
        c['3cae537a'] += 1
    elif '5cd66aa1' in r['canonical']:
        c['5cd66aa1'] += 1
    elif 'knox-demand.pages.dev' in r['canonical']:
        c['apex/current'] += 1
    else:
        c[r['canonical'][:60]] += 1
for k, v in c.most_common(10):
    print(' ', v, k)
print('duplicate titles:')
t = Counter(r['title'] for r in rows if r['title'])
for title, n in [(k, v) for k, v in t.items() if v > 1]:
    print(' ', n, title[:100])
print('\nALL PROBLEMS:')
for r in rows:
    if r['status'] != 'OK':
        print(f"{r['path']:<58} {r['http']} | H1:{r['h1_count']:>2} | meta:{r['meta_len']:>3} | schema:{r['schema'][:40]:<42} | {r['status']}")