import csv, json
from collections import Counter

CSV = 'C:/Users/Nathans first comput/knox/audit_output.csv'
INDEX = 'C:/Users/Nathans first comput/knox/search-index.json'

with open(CSV, newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

print('CSV rows:', len(rows))
print('CSV fieldnames:', list(rows[0].keys()))
stripped = lambda s: (s or '').strip()

non200 = [r for r in rows if stripped(r.get('http')) != '200']
print('non-200:', len(non200))
for r in non200[:20]:
    print('  ', r.get('slug'), r.get('http'))

missing_title = [r['slug'] for r in rows if not stripped(r.get('title'))]
missing_meta = [r['slug'] for r in rows if not stripped(r.get('meta'))]
missing_h1 = [r['slug'] for r in rows if not stripped(r.get('h1'))]
no_schema = [r['slug'] for r in rows if not stripped(r.get('schema'))]
print('missing title:', len(missing_title), missing_title[:10])
print('missing meta:', len(missing_meta), missing_meta[:10])
print('missing h1:', len(missing_h1), missing_h1[:10])
print('no schema:', len(no_schema), no_schema[:10])

idx = json.load(open(INDEX))
idx_slugs = [x['slug'] for x in idx['pages']]
print('index entries:', len(idx_slugs), ' unique:', len(set(idx_slugs)))
print('dup slugs in index:', [s for s,c in Counter(idx_slugs).items() if c>1][:10])

row_slugs = [r['slug'] for r in rows]
print('row slugs unique:', len(set(row_slugs)))
print('rows with dup slug:', [s for s,c in Counter(row_slugs).items() if c>1][:10])

# compare
idx_set = set(idx_slugs)
row_set = set(row_slugs)
print('index slugs:', len(idx_set), ' row slugs:', len(row_set))
print('in index but not on site:', sorted(idx_set - row_set)[:10])
print('on site but not in index:', sorted(row_set - idx_set)[:10])

# per-slug status table
print('\n=== FINAL TABLE (all slugs) ===')
print('Slug | HTTP | Title | H1 | Meta? | Schema?')
for r in sorted(rows, key=lambda x: x['slug']):
    print(r['slug'], '|', r['http'], '|', (r['title'] or '')[:40], '|', (r['h1'] or '')[:30], '|', 'Y' if stripped(r.get('meta')) else 'N', '|', 'Y' if stripped(r.get('schema')) else 'N')
