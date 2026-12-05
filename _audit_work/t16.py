import csv, json
from collections import Counter

rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
idxslugs = {p['slug'] for p in idx}
home = 'Knox Demand | Every Homeowner Question, Answered'

def esc(x):
    return (x or '').replace('|', '\\|').replace('\n', ' ')

def issues(r):
    out = []
    if r['slug'] not in idxslugs:
        out.append('not in search-index')
    if r['meta_len'] == '0':
        out.append('no meta')
    if r['h1_count'] == '0':
        out.append('no H1')
    if r['ld_bad_url'] not in ('0', ''):
        out.append('bad JSON-LD URL')
    if r['ld_bad'] not in ('0', ''):
        out.append('invalid JSON-LD')
    if r['title'] == home and r['slug'] not in idxslugs:
        out.append('serves homepage (soft 404)')
    return '; '.join(out) if out else 'OK'

with open('_audit_work/audit_report.md', 'w', encoding='utf-8') as f:
    f.write('| Page | HTTP | Title | H1 | Meta | Schema | Status |\n')
    f.write('|---|---|---|---|---|---|---|\n')
    for r in rows:
        f.write('| {slug} | {status} | {title} | {h1} | {meta} | {ld} | {iss} |\n'.format(
            slug=esc(r['slug']), status=r['status'],
            title=esc(r['title']) or '—', h1=esc(r['h1']) or '—',
            meta=esc(r['meta'])[:140] or '—',
            ld=esc(r['ld_types']) or 'none', iss=esc(issues(r))))

cnt = Counter(issues(r) if issues(r) != 'OK' else 'OK' for r in rows)
print('total:', len(rows))
print('OK:', cnt.get('OK', 0))
print('issue variants:', len([k for k in cnt if k != 'OK']))
for k, v in cnt.most_common(12):
    print(v, '|', k[:110])

print('\nindexed OK (no issues other than global noindex/canonical):',
      sum(1 for r in rows if r['slug'] in idxslugs and issues(r) == 'OK'))
print('indexed with issues:', sum(1 for r in rows if r['slug'] in idxslugs and issues(r) != 'OK'))
print('non-indexed:', sum(1 for r in rows if r['slug'] not in idxslugs))
print('\nwrote _audit_work/audit_report.md')
