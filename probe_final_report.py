import json, re, csv

rows = list(csv.DictReader(open('audit_results.csv')))
d = json.load(open('search-index.json'))
pages = d.get('pages', d)
items = pages if isinstance(pages, list) else list(pages.values())

# Re-extract a few extra fields
for r in rows:
    r['title_len'] = len(r['title'] or '')
    r['meta_present'] = bool(r['meta_desc'])
    r['schema_valid'] = r['schema_count'] > 0

# Duplicate meta description check across pages (title only — skip, keep simple)

# title length buckets
buckets = {'<40':0, '40-49':0, '50-59':0, '60+':0}
for r in rows:
    l = r['title_len']
    if l < 40: buckets['<40']+=1
    elif l < 50: buckets['40-49']+=1
    elif l < 60: buckets['50-59']+=1
    else: buckets['60+']+=1
print('Title length buckets:', buckets)

# The 15 pages with no plain meta description
no_md = [r['slug'] for r in rows if not r['meta_desc']]
print('No plain meta description (15):', no_md)

# The 22 invalid JSON-LD
bad_schema = [r for r in rows if r['schema_count'] and r['schema'] and not _valid_json(r['schema'])]
print('Invalid JSON-LD count:', len(bad_schema))
for b in bad_schema[:20]:
    print(' ', b['slug'], '|', b['error'])

def _valid_json(s):
    import json as J
    try:
        J.loads(s); return True
    except Exception:
        return False

# schema types
from collections import Counter
types = Counter()
for r in rows:
    s = r['schema'] or ''
    m = re.search(r'"@type":\s*"([^"]+)"', s)
    if m: types[m.group(1)] += 1
print('Schema types:', dict(types))

def _valid_json(s):
    import json as J
    try:
        J.loads(s); return True
    except Exception:
        return False

# schema types
from collections import Counter
types = Counter()
for r in rows:
    s = r['schema'] or ''
    m = re.search(r'"@type":\s*"([^"]+)"', s)
    if m: types[m.group(1)] += 1
print('Schema types:', dict(types))

# H1 missing
no_h1 = [r['slug'] for r in rows if not r['h1']]
print('No H1:', len(no_h1))

# HTTP
http_counts = Counter(r['http'] for r in rows)
print('HTTP:', dict(http_counts))

# Save a compact report
with open('final_report.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['slug', 'http', 'title', 'title_len', 'h1', 'meta_desc', 'schema_valid', 'status'])
    for r in rows:
        status = 'OK'
        issues = []
        if r['http'] != 200: issues.append('HTTP'+str(r['http']))
        if not r['h1']: issues.append('NO_H1')
        if not r['meta_desc']: issues.append('NO_META_DESC')
        if r['schema_count'] and r['schema'] and not _valid_json(r['schema']): issues.append('BAD_SCHEMA')
        if issues:
            status = 'ISSUES:' + ';'.join(issues)
        w.writerow([r['slug'], r['http'], r['title'], r['title_len'], r['h1'], r['meta_desc'], r['schema_valid'], status])

print('wrote final_report.tsv with', len(rows), 'rows')
