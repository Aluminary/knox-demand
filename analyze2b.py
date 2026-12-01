import csv, json, re

rows = list(csv.DictReader(open('audit_output.csv', newline='', encoding='utf-8')))
missing = [r['slug'] for r in rows if not (r.get('meta') or '').strip()]
print('MISSING META (' + str(len(missing)) + '):')
for s in sorted(missing):
    print('  ', s)
print()

types = {}
for r in rows:
    m = re.search(r'"@type":\s*"([^"]+)"', r['schema'])
    if m:
        types[m.group(1)] = types.get(m.group(1), 0) + 1
print('SCHEMA TYPES:', types)
print()

bad = [r for r in rows if r['schema'].count('//') > 2 or 'http://http' in r['schema']]
print('schema with multiple // or double protocol:', len(bad))
for r in bad[:5]:
    print('  ', r['slug'])
    print('     ', r['schema'][:250])
print()

# samples of schema by type
for r in rows:
    if '"@type": "Article"' in r['schema']:
        print('ARTICLE sample:')
        print('  ', r['schema'][:220])
        break
for r in rows:
    if '"@type": "FAQPage"' in r['schema'] and 'mainEntity' in r['schema']:
        print('FAQPage sample:')
        print('  ', r['schema'][:220])
        break
