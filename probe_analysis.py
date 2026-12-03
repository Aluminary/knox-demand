import json, re, csv

d = json.load(open('search-index.json'))
pages = d.get('pages', d)
items = pages if isinstance(pages, list) else list(pages.values())

# load audit results
rows = list(csv.DictReader(open('audit_results.csv')))
by_slug = {r['slug']: r for r in rows}

# Validate JSON-LD in results
import json as J
valid_schema = 0
invalid_schema = 0
sample_schema = []
for r in rows:
    if r['schema_count'] and r['schema']:
        try:
            J.loads(r['schema'])
            valid_schema += 1
        except Exception as e:
            invalid_schema += 1
            if len(sample_schema) < 3:
                sample_schema.append((r['slug'], str(e)))
print('valid JSON-LD:', valid_schema, 'invalid:', invalid_schema, 'sample:', sample_schema)

# title length distribution
from collections import Counter
lens = Counter()
for r in rows:
    t = r['title'] or ''
    lens[len(t)] += 1
print('title length distribution:', dict(sorted(lens.items())))

# h1 presence
no_h1 = [r['slug'] for r in rows if not r['h1']]
print('no h1:', len(no_h1), no_h1[:10])

# meta desc presence
no_md = [r['slug'] for r in rows if not r['meta_desc']]
print('no meta desc:', len(no_md))

# schema type
types = Counter()
for r in rows:
    s = r['schema'] or ''
    m = re.search(r'"(@type|"type")["\']\s*:\s*["\']([^"\']+)', s)
    if m:
        types[m.group(2)] += 1
print('schema types:', dict(types))

# schema field sample
flds = Counter()
for r in rows:
    s = r['schema'] or ''
    for f in ['name', 'alternateName', 'description', 'about', 'author', 'datePublished', 'mainEntity']:
        if '"%s"' % f in s or "'%s'" % f in s:
            flds[f] += 1
print('schema fields:', dict(flds))

# show a sample full schema for one page
for r in rows[:3]:
    print('---', r['slug'], '---')
    print('title:', r['title'])
    print('h1:', r['h1'])
    print('meta:', r['meta_desc'])
    print('schema:', r['schema'][:600])
