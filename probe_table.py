import csv

rows = list(csv.DictReader(open('final_report.tsv')))
# sort by slug
rows.sort(key=lambda r: r['slug'])

def clean(s):
    return (s or '').replace('|', '/').replace('\\', '/')

print('Page | HTTP | Title | H1 | Meta | Schema | Status')
print('=' * 120)
for r in rows:
    slug = r['slug']
    http = r['http']
    title = clean(r['title']) if r['title'] else 'NONE'
    h1 = clean(r['h1']) if r['h1'] else 'NONE'
    # meta: present or missing
    md = r['meta_desc']
    meta = md[:50] + '...' if md and len(md) > 50 else (md or 'MISSING')
    schema = 'valid' if r['schema_valid'] else 'INVALID'
    status = clean(r['status'])
    print(f"{slug} | {http} | {title} | {h1} | {meta} | {schema} | {status}")

print('=' * 120)
print(f'Total rows: {len(rows)}')
