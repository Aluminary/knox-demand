import json

rows = json.load(open('_cron_audit_20261206.json', encoding='utf-8'))
by = {r['path']: r for r in rows}

def meta_cell(r):
    n = r.get('desc_name') or ''
    og = r.get('desc_og') or ''
    if n and og:
        return f'{len(n)} ch (name+og)'
    if n:
        return f'{len(n)} ch (name)'
    if og:
        return f'og only ({len(og)} ch)'
    return 'NONE'

def schema_cell(r):
    if not r.get('ld_count'):
        return 'NONE'
    return f"{','.join(r.get('ld_types', []))} ({r['ld_count']}, valid={r.get('ld_valid')})"

def status_cell(r):
    if r['path'] == '/':
        return 'homepage'
    issues = []
    if r.get('soft_404'):
        issues.append('soft 404 (homepage body)')
    if not r.get('title'):
        issues.append('missing title')
    if len(r.get('title', '')) > 60:
        issues.append(f"title {len(r['title'])}>60")
    if not r.get('desc_name'):
        issues.append('missing meta description (og only)')
    if r.get('h1_count', 0) == 0:
        issues.append('missing H1')
    if r.get('h1_count', 0) > 1:
        issues.append(f"multiple H1 ({r['h1_count']})")
    if not r.get('ld_count'):
        issues.append('no JSON-LD')
    elif not r.get('ld_valid'):
        issues.append('invalid JSON-LD')
    # noindex/no canonical are sitewide; noted in footnote, not per row
    return '; '.join(issues) if issues else 'OK'

# specific exception set: soft 404s, /search, page20, 15 og-only pages
soft = [r for r in rows if r['path'] != '/' and r.get('soft_404')]
ogonly = [r for r in rows if not r.get('desc_name') and r.get('desc_og')]
page20 = by.get('/page20-toddler-bed')
search = by.get('/search')
sel = soft + [search, page20] + ogonly
# dedupe preserving order
seen = set(); sel2 = []
for r in sel:
    if r['path'] not in seen:
        seen.add(r['path']); sel2.append(r)
sel2.sort(key=lambda r: (r['path'] != '/search', r['path']))

print('SELECT', len(sel2))
print('soft', len(soft), 'ogonly', len(ogonly), 'page20', bool(page20), 'search', bool(search))
with open('_cron_exceptions.md', 'w', encoding='utf-8') as f:
    f.write('# SEO content exceptions — 5cd66aa1\n\n')
    f.write('Scope: 700 URLs. All 700 return HTTP 200, but all 700 also lack a canonical tag and return `X-Robots-Tag: noindex` (sitewide). These 24 rows are the pages with page-specific content issues.\n\n')
    f.write('| Page | HTTP | Title | H1 | Meta | Schema | Status |\n')
    f.write('|---|---|---|---|---|---|---|\n')
    for r in sel2:
        title = (r.get('title') or '')[:110].replace('|', '\\|')
        h1 = ((r.get('h1') or [''])[0] or '')[:90].replace('|', '\\|')
        st = status_cell(r)
        line = f"| `{r['path']}` | {r['http']} | {title} | {h1} | {meta_cell(r)} | {schema_cell(r)} | {st} |"
        f.write(line + '\n')
        print(line)
