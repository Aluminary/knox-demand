import json, csv, re

rows = json.load(open('_live_audit_1204_fresh.json'))
si = {e['slug'] for e in json.load(open('_live_si.json'))['pages']}

def clean(s): return re.sub(r'\s+', ' ', s or '').replace('|', '\\|')
def schema(r):
    t = ','.join(r.get('ld_types') or []) or 'NONE'
    if r.get('url_bugs'): t += ' +BADURL'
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
def meta_cell(r):
    m = r.get('meta_desc') or ''
    return 'missing' if not m else f'{len(m)} chars'

print('| Page | HTTP | Title | H1 | Meta | Schema | Status |')
print('|---|---|---|---|---|---|---|')
for r in sorted(rows, key=lambda x: x['url']):
    c = crit(r)
    if c:
        print(f"| {r['url']} | {r['status']} | {clean(r.get('title'))} | {clean(r.get('h1')) or '—'} | {meta_cell(r)} | {schema(r)} | {c} |")

print('\nSUMMARY')
print('rows', len(rows), 'critical', sum(1 for r in rows if crit(r)))
print('status', {s: sum(1 for r in rows if r['status'] == s) for s in set(r['status'] for r in rows)})
print('no meta', sum(1 for r in rows if not r.get('meta_desc')))
print('h1 != 1', [(r['url'], r.get('h1_count')) for r in rows if r.get('h1_count') != 1])
print('url bugs', sum(1 for r in rows if r.get('url_bugs')))
print('not in SI', [r['url'] for r in rows if not r['in_si']])
print('ld invalid', sum(1 for r in rows if r.get('ld_invalid')))
print('meta lengths', {k: sum(1 for r in rows if (lambda m: ('missing' if not m else '<120' if len(m) < 120 else '120-149' if len(m) <= 149 else '150-160'))(r.get('meta_desc'))) for k in ['missing','<120','120-149','150-160']})
print('title <50', sum(1 for r in rows if len(r.get('title') or '') < 50), 'median', sorted(len(r.get('title') or '') for r in rows)[len(rows)//2])