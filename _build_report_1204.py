import json, csv, re
from collections import defaultdict

rows = json.load(open('_live_audit_1204_fresh.json'))
si = {e['slug'] for e in json.load(open('_live_si.json'))['pages']}

def meta_status(r):
    m = r.get('meta_desc')
    if not m: return 'MISSING'
    n = len(m)
    if n < 120: return f'SHORT({n})'
    if n > 160: return f'LONG({n})'
    return f'ok({n})'

def schema_status(r):
    bugs = bool(r.get('url_bugs'))
    types = ','.join(r.get('ld_types') or [])
    if r.get('ld_invalid'): return f'INVALID({r["ld_invalid"]})'
    return ('URL BUG ' if bugs else '') + (types or 'NONE')

def status(r):
    issues = []
    if r['status'] != 200: issues.append('HTTP')
    if not r.get('meta_desc'): issues.append('meta-missing')
    elif len(r['meta_desc']) < 120: issues.append(f'meta-short({len(r["meta_desc"])})')
    if r.get('h1_count') != 1: issues.append('h1-missing' if r.get('h1_count') == 0 else 'h1-multi')
    if r.get('url_bugs'): issues.append('schema-url')
    if not r['in_si']: issues.append('not-in-SI')
    return '; '.join(issues) if issues else 'OK'

out = []
for r in sorted(rows, key=lambda x: (x['status'] != 200, x['url'])):
    out.append({
        'page': r['url'], 'http': r['status'], 'title': r.get('title') or '',
        'h1': r.get('h1') or '', 'meta': r.get('meta_desc') or '',
        'schema': schema_status(r), 'status': status(r),
    })

with open('_seo_audit_1204.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['page','http','title','h1','meta','schema','status'])
    w.writeheader(); w.writerows(out)

issues = [r for r in out if r['status'] != 'OK']
print('total', len(out), 'issues', len(issues))
print('\n'.join(f"{r['page']} | {r['http']} | {r['status']} | meta={meta_status(r)}" for r in issues))
print('\nTitle lens: <50:', sum(1 for r in out if len(r['title']) < 50), '50-60:', sum(1 for r in out if 50 <= len(r['title']) <= 60), '>60:', sum(1 for r in out if len(r['title']) > 60))
print('Meta lens: <120:', sum(1 for r in out if 0 < len(r['meta']) < 120), '120-149:', sum(1 for r in out if 120 <= len(r['meta']) <= 149), '150-160:', sum(1 for r in out if 150 <= len(r['meta']) <= 160), '>160:', sum(1 for r in out if len(r['meta']) > 160))