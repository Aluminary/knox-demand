import json, csv, re
from collections import defaultdict, Counter

rows = json.load(open('_live_audit_1204_fresh.json'))
si = {e['slug'] for e in json.load(open('_live_si.json'))['pages']}

def clean(s): return re.sub(r'\s+', ' ', s or '').strip()
def meta_len(r):
    m = r.get('meta_desc') or ''
    return len(m)
def schema(r):
    t = ','.join(r.get('ld_types') or []) or 'NONE'
    if r.get('url_bugs'): t += ' +BADURL'
    if r.get('ld_invalid'): t += ' +INVALIDJSON'
    return t
def crit(r):
    x = []
    if r['status'] != 200: x.append('HTTP!=200')
    if not r.get('meta_desc'): x.append('meta missing')
    if r.get('h1_count') != 1: x.append('H1 missing' if r.get('h1_count') == 0 else 'H1 x%d' % r['h1_count'])
    if r.get('url_bugs'): x.append('schema URL bug')
    if not r['in_si']: x.append('not in search-index')
    if r.get('ld_invalid'): x.append('JSON-LD invalid')
    return '; '.join(x)

recs = []
for r in sorted(rows, key=lambda x: x['url']):
    recs.append({'r': r, 'c': crit(r)})

with open('_seo_audit_1204.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Page','HTTP','Title','H1','Meta','Schema','Status'])
    for item in recs:
        r, c = item['r'], item['c']
        w.writerow([r['url'], r['status'], clean(r.get('title')), clean(r.get('h1')),
                   (r.get('meta_desc') or 'MISSING'), schema(r), c or 'OK'])

print('rows', len(recs), 'critical', sum(1 for item in recs if item['c']))
print('\n--- CRITICAL TABLE ---')
for item in recs:
    r, c = item['r'], item['c']
    if c:
        print(f"| {r['url']} | {r['status']} | {clean(r.get('title'))} | {clean(r.get('h1')) or '—'} | {meta_len(r)} chars | {schema(r)} | {c} |")

print('\n--- TITLE DUP GROUPS (top 10) ---')
t = defaultdict(list)
for r in rows: t[clean(r.get('title'))].append(r['url'])
for k, v in sorted(((k, v) for k, v in t.items() if len(v) > 1), key=lambda x: -len(x[1]))[:10]:
    print(f"| {len(v)} | {clean(k)[:90]} | {', '.join(v[:3])}{' …' if len(v) > 3 else ''} |")
print('groups', sum(1 for v in t.values() if len(v) > 1), 'pages in groups', sum(len(v) for v in t.values() if len(v) > 1))