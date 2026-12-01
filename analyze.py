import csv, json

CSV = 'C:/Users/Nathans first comput/knox/audit_output.csv'
INDEX = 'C:/Users/Nathans first comput/knox/search-index.json'

rows = list(csv.DictReader(open(CSV)))
print('total rows:', len(rows))

non200 = [r for r in rows if r['http'] != '200']
print('non-200:', len(non200))
for r in non200:
    print('  ', r['slug'], r['http'])

missing_title = [r['slug'] for r in rows if not r['title'].strip()]
missing_meta = [r['slug'] for r in rows if not r['meta'].strip()]
missing_h1 = [r['slug'] for r in rows if not r['h1'].strip()]
no_schema = [r['slug'] for r in rows if not r['schema'].strip()]
print('missing title:', len(missing_title), missing_title[:10])
print('missing meta:', len(missing_meta), missing_meta[:10])
print('missing h1:', len(missing_h1), missing_h1[:10])
print('no schema:', len(no_schema), no_schema[:10])

# load index slugs
idx = json.load(open(INDEX))
idx_slugs = set(x['slug'] for x in idx['pages'])
row_slugs = set(r['slug'] for r in rows)
print('index slugs:', len(idx_slugs), ' row slugs:', len(row_slugs))
print('in index but not fetched:', sorted(idx_slugs - row_slugs)[:10])
print('fetched but not in index:', sorted(row_slugs - idx_slugs)[:10])

# schema type breakdown
types = {}
for r in rows:
    s = r['schema']
    m = None
    try:
        import re
        m = re.search(r'"@type":\s*"([^"]+)"', s)
    except Exception:
        pass
    if m:
        t = m.group(1)
        types[t] = types.get(t, 0) + 1
print('schema types:', types)
