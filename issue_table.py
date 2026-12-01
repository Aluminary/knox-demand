import csv, re

rows = list(csv.DictReader(open('audit_output.csv', newline='', encoding='utf-8')))
def clean(s):
    return (s or '').strip()

# schema issues: double protocol / multiple //
schema_bad = [r for r in rows if r['schema'].count('//') > 2 or 'http://http' in r['schema']]
print('Schema-malformed pages (' + str(len(schema_bad)) + '):')
for r in schema_bad:
    print('  ', r['slug'], '|', clean(r['schema'])[:120])

print()
# missing meta
missing_meta = [r for r in rows if not clean(r.get('meta'))]
print('Missing meta pages (' + str(len(missing_meta)) + '):')
for r in missing_meta:
    print('  ', r['slug'], '|', clean(r.get('title')), '|', clean(r.get('h1')))

# overlap
s_set = set(r['slug'] for r in schema_bad)
m_set = set(r['slug'] for r in missing_meta)
print()
print('Overlap (both schema-malformed AND missing meta):', sorted(s_set & m_set))
print('Schema-only:', sorted(s_set - m_set))
print('Meta-only:', sorted(m_set - s_set))

# schema presence summary
has_schema = [r for r in rows if clean(r.get('schema'))]
print()
print('Schema present:', len(has_schema))
