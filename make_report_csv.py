import csv, json

rows = list(csv.DictReader(open('audit_live.csv', encoding='utf-8')))
idx = {p['slug']: p for p in json.load(open('search-index.json', encoding='utf-8'))['pages']}
hp_title = 'Knox Demand | Every Homeowner Question, Answered'
hp_h1 = 'Every Homeowner Question,Answered — in Plain English.'

out = []
for r in rows:
    slug = r['page'].lstrip('/')
    p = idx.get(slug)
    issues = []
    if r['status'] != '200':
        issues.append(f"HTTP {r['status']}")
    if not r['title']:
        issues.append('missing title')
    if not r['meta']:
        issues.append('missing meta')
    if not r['h1']:
        issues.append('missing H1')
    if str(r['schema_bad_url']) not in ('0', ''):
        issues.append('malformed JSON-LD URL')
    if str(r['schema_invalid']) not in ('0', ''):
        issues.append('invalid JSON-LD')
    if r['title'] == hp_title and r['h1'] == hp_h1 and r['page'] != '/index.html':
        issues.append('SOFT 404 (homepage content)')
    if p and r['title'].strip() != p.get('title', '').strip():
        issues.append('index title stale')
    if r['indexed'] == 'False' and not issues:
        issues.append('not in search-index')
    status = '; '.join(issues) if issues else 'OK'
    schema = f"{r['schema_types'] or 'none'}" + (f" ({r['schema_blocks']} block(s))" if r['schema_blocks'] not in ('0', '') else '')
    out.append({
        'Page': r['page'],
        'HTTP': r['status'],
        'Title': r['title'],
        'H1': r['h1'],
        'Meta': r['meta'],
        'Schema': schema,
        'Status': status,
        'In search-index': r['indexed'],
    })

with open('seo_audit_report.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['Page', 'HTTP', 'Title', 'H1', 'Meta', 'Schema', 'Status', 'In search-index'])
    w.writeheader()
    w.writerows(out)

print('wrote seo_audit_report.csv rows:', len(out))
print('OK rows:', sum(1 for r in out if r['Status'] == 'OK'))
print('non-OK rows:', sum(1 for r in out if r['Status'] != 'OK'))
