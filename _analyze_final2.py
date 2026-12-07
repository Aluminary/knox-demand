import json, collections, os, csv

rows = json.load(open('_cron_audit_20261206.json', encoding='utf-8'))
by_path = {r['path']: r for r in rows}
print('total', len(rows))
print('http 200', sum(1 for r in rows if r['http'] == 200))
print('x_robots', collections.Counter(r.get('x_robots', '') for r in rows))
print('missing title', sum(1 for r in rows if not r.get('title')))
print('missing name meta', sum(1 for r in rows if not r.get('desc_name')))
print('og only', sum(1 for r in rows if not r.get('desc_name') and r.get('desc_og')))
print('both meta', sum(1 for r in rows if r.get('desc_name') and r.get('desc_og')))
print('missing h1', sum(1 for r in rows if r.get('h1_count', 0) == 0))
print('multi h1', sum(1 for r in rows if r.get('h1_count', 0) > 1))
print('no ld', sum(1 for r in rows if r.get('ld_count', 0) == 0))
print('invalid ld', sum(1 for r in rows if r.get('ld_count', 0) and not r.get('ld_valid')))
print('missing canonical', sum(1 for r in rows if not r.get('canonical')))
print('title >60', [(r['path'], len(r['title'])) for r in rows if len(r.get('title', '')) > 60])
print('meta >160', [(r['path'], len(r.get('desc_name', ''))) for r in rows if len(r.get('desc_name', '')) > 160])
print('soft404 excl /', [r['path'] for r in rows if r.get('soft_404') and r['path'] != '/'])
print('soft404 incl /', [r['path'] for r in rows if r.get('soft_404')])
print('schema types', collections.Counter(t for r in rows for t in r.get('ld_types', [])))
print('ld count per page', collections.Counter(r.get('ld_count', 0) for r in rows))

# duplicates
groups = collections.defaultdict(list)
for r in rows:
    if r.get('title'):
        groups[r['title']].append(r['path'])
dups = {k: v for k, v in groups.items() if len(v) > 1}
print('dup groups', len(dups), 'pages in dup groups', sum(len(v) for v in dups.values()))
print('top dup groups', sorted(((len(v), k) for k, v in dups.items()), reverse=True)[:10])

# search index coverage
import subprocess
UA = 'Mozilla/5.0'
out = subprocess.run(['curl', '-s', '-A', UA, 'https://5cd66aa1.knox-demand.pages.dev/search-index.json'], capture_output=True, text=True)
si = json.loads(out.stdout)['pages']
si_slugs = {p['slug'] for p in si}
print('\nSI entries', len(si_slugs))
print('SI slugs not in crawl', [s for s in si_slugs if ('/' + s[:-5] if s.endswith('.html') and s != 'index.html' else '/' if s == 'index.html' else '/' + s) not in by_path])
crawl_slugs = {r['slug'] for r in rows}
print('crawl not in SI', sorted(crawl_slugs - si_slugs))

# exception table for requested columns
def meta_cell(r):
    n = r.get('desc_name') or ''
    og = r.get('desc_og') or ''
    if n and og:
        return f'{len(n)} chars (name+og)'
    if n:
        return f'{len(n)} chars (name only)'
    if og:
        return f'only og ({len(og)} chars)'
    return 'NONE'

def schema_cell(r):
    if not r.get('ld_count'):
        return 'NONE'
    return f"{','.join(r.get('ld_types', []))} ({r['ld_count']}, valid={r.get('ld_valid')})"

def status_cell(r):
    issues = []
    if r['http'] != 200:
        issues.append(f"HTTP {r['http']}")
    if r['path'] == '/':
        pass
    elif r.get('soft_404'):
        issues.append('soft 404 (homepage body)')
    if not r.get('title'):
        issues.append('missing title')
    if len(r.get('title', '')) > 60:
        issues.append(f"title {len(r['title'])}>60")
    if not r.get('desc_name'):
        issues.append('missing meta description')
    if r.get('h1_count', 0) == 0:
        issues.append('missing H1')
    if r.get('h1_count', 0) > 1:
        issues.append(f"multiple H1 ({r['h1_count']})")
    if not r.get('ld_count'):
        issues.append('no JSON-LD')
    elif not r.get('ld_valid'):
        issues.append('invalid JSON-LD')
    if not r.get('canonical'):
        issues.append('missing canonical')
    if r.get('x_robots'):
        issues.append('x-robots noindex')
    return '; '.join(issues) if issues else 'OK'

exc = [r for r in rows if status_cell(r) != 'OK']
print('\nexception rows', len(exc))
with open('_cron_exceptions.md', 'w', encoding='utf-8') as f:
    f.write('| Page | HTTP | Title | H1 | Meta | Schema | Status |\n|---|---|---|---|---|---|---|\n')
    for r in sorted(exc, key=lambda x: x['path']):
        f.write(f"| `{r['path']}` | {r['http']} | {r.get('title','')[:120]} | {(r.get('h1') or [''])[0][:100]} | {meta_cell(r)} | {schema_cell(r)} | {status_cell(r)} |\n")
print('wrote _cron_exceptions.md', len(exc))

# full requested table
with open('_cron_full_table.md', 'w', encoding='utf-8') as f:
    f.write('| Page | HTTP | Title | H1 | Meta | Schema | Status |\n|---|---|---|---|---|---|---|\n')
    for r in sorted(rows, key=lambda x: x['path']):
        f.write(f"| `{r['path']}` | {r['http']} | {r.get('title','')[:120]} | {(r.get('h1') or [''])[0][:100]} | {meta_cell(r)} | {schema_cell(r)} | {status_cell(r)} |\n")
print('wrote _cron_full_table.md', len(rows))
