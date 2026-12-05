import csv, collections
rows = list(csv.DictReader(open('_audit_live.csv', encoding='utf-8-sig')))
print('=== broken_url ===')
for r in rows:
    if (r.get('broken_url') or '').strip().lower() == 'true':
        print(r['slug'], '|', r.get('title', '')[:80], '| final:', r.get('final'))
print('\n=== missing meta (first 20) ===')
n = 0
for r in rows:
    if not (r.get('meta') or '').strip():
        n += 1
        print(r['slug'], '|', r.get('title', '')[:80])
print('total:', n)
print('\n=== statuses ===', collections.Counter(r.get('status') for r in rows))
print('=== ld types ===')
c = collections.Counter()
for r in rows:
    for t in (r.get('ld_types') or '').split('|'):
        if t: c[t] += 1
print(c.most_common(20))
