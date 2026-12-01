import csv

rows = list(csv.DictReader(open('audit_output.csv', newline='', encoding='utf-8')))
def clean(s):
    return (s or '').strip()

schema_bad = set(r['slug'] for r in rows if r['schema'].count('//') > 2 or 'http://http' in r['schema'])
missing_meta = set(r['slug'] for r in rows if not clean(r.get('meta')))

# build issue rows
issues = []
for r in rows:
    slug = r['slug']
    is_schema = slug in schema_bad
    is_meta = slug in missing_meta
    if is_schema or is_meta:
        meta_txt = 'MISSING' if is_meta else 'present'
        schema_txt = 'MALFORMED' if is_schema else 'present'
        status = 'ISSUE'
        issues.append((slug, r['http'], clean(r['title']), clean(r['h1']), meta_txt, schema_txt, status))

print('ISSUE PAGES SUMMARY')
print('=' * 100)
print('Page | HTTP | Title | H1 | Meta | Schema | Status')
print('-' * 100)
for slug, http, title, h1, meta, schema, status in sorted(issues):
    print(f'{slug} | {http} | {title[:38]} | {h1[:26]} | {meta} | {schema} | {status}')
print()
print('Total issue pages:', len(issues))
