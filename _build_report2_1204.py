import json, csv
from collections import Counter, defaultdict

rows = json.load(open('_live_audit_1204_fresh.json'))
si = {e['slug'] for e in json.load(open('_live_si.json'))['pages']}

out = []
for r in sorted(rows, key=lambda x: x['url']):
    m = r.get('meta_desc') or ''
    out.append({
        'page': r['url'], 'http': r['status'], 'title': r.get('title') or '',
        'h1': r.get('h1') or '', 'meta': m, 'schema': ','.join(r.get('ld_types') or []),
        'url_bug': bool(r.get('url_bugs')), 'in_si': r['in_si'],
        'h1_count': r.get('h1_count'), 'ld_invalid': r.get('ld_invalid', 0),
    })

def crit(r):
    issues = []
    if r['http'] != 200: issues.append('HTTP!=200')
    if not r['meta']: issues.append('meta-missing')
    if r['h1_count'] != 1: issues.append('h1-missing' if r['h1_count'] == 0 else 'h1-multi')
    if r['url_bug']: issues.append('schema-url')
    if not r['in_si']: issues.append('not-in-SI')
    if r['ld_invalid']: issues.append('ld-invalid')
    return '; '.join(issues)

with open('_seo_audit_1204.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['page','http','title','h1','meta','schema','status'])
    w.writeheader()
    for r in out:
        r2 = dict(r); r2['status'] = crit(r)
        w.writerow({k: r2[k] for k in ['page','http','title','h1','meta','schema','status']})

print('total', len(out), 'critical issues', sum(1 for r in out if crit(r)))
print('\n-- critical issue pages --')
for r in out:
    c = crit(r)
    if c:
        print(f"{r['page']} | {r['http']} | {c} | meta={len(r['meta'])} | schema={r['schema']}")
print('\n-- meta length --', Counter('missing' if not r['meta'] else ('<120' if len(r['meta'])<120 else ('120-149' if len(r['meta'])<=149 else '150-160')) for r in out))
print('title length: min', min(len(r['title']) for r in out), 'median', sorted(len(r['title']) for r in out)[len(out)//2], 'max', max(len(r['title']) for r in out))
print('title <50:', sum(1 for r in out if len(r['title']) < 50), '>60:', sum(1 for r in out if len(r['title']) > 60))
print('unique titles', len({r['title'] for r in out}), 'dup pages', len(out) - len({r['title'] for r in out}))