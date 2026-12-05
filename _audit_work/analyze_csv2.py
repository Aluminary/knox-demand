import csv, collections
rows = list(csv.DictReader(open('_audit_live.csv', encoding='utf-8-sig')))
print('rows:', len(rows))
print('status:', dict(collections.Counter(r.get('status', '') for r in rows)))
print('missing meta:', sum(1 for r in rows if not (r.get('meta') or '').strip()))
print('missing h1:', sum(1 for r in rows if not (r.get('h1') or '').strip()))
print('ld_count 0:', sum(1 for r in rows if r.get('ld_count') in ('0', '0.0', '')))
print('ld_bad>0:', sum(1 for r in rows if r.get('ld_bad') not in ('0', '', '0.0')))
print('broken_url true:', sum(1 for r in rows if (r.get('broken_url') or '').strip().lower() == 'true'))
print('final missing:', sum(1 for r in rows if not (r.get('final') or '').strip()))
print('error nonempty:', sum(1 for r in rows if (r.get('error') or '').strip()))
print('---missing meta rows---')
for r in rows:
    if not (r.get('meta') or '').strip():
        print(r.get('slug'), '|', r.get('status'), '|', r.get('title'))
