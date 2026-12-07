import csv
rows = list(csv.DictReader(open('_audit_apex_fresh_202612052345.csv', encoding='utf-8-sig')))
none = [r['path'] for r in rows if not (r.get('canonical') or '').strip()]
old = [r['path'] for r in rows if '3cae537a' in (r.get('canonical') or '')]
apex = [r['path'] for r in rows if 'knox-demand.pages.dev' in (r.get('canonical') or '') and '3cae537a' not in (r.get('canonical') or '')]
print('can none', len(none), none)
print('can old', len(old))
print('can apex', len(apex), apex)
