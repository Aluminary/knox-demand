import csv, json, re, sys
from collections import Counter

csv_path = sys.argv[1] if len(sys.argv) > 1 else 'audit_output.csv'
rows = list(csv.reader(open(csv_path, encoding='utf-8')))
header = rows[0]
data = rows[1:]

def field(r, i):
    return r[i] if i < len(r) else ''

# count empty / schema present
empty_title = [r[0] for r in data if not field(r,2).strip()]
empty_h1 = [r[0] for r in data if not field(r,3).strip()]
empty_meta = [r[0] for r in data if not field(r,4).strip()]
no_schema = [r[0] for r in data if 'application/ld+json' not in field(r,5)]

print('Total pages:', len(data))
print('Empty title:', len(empty_title), empty_title[:10])
print('Empty H1:', len(empty_h1), empty_h1[:10])
print('Empty meta desc:', len(empty_meta), empty_meta[:10])
print('No JSON-LD:', len(no_schema), no_schema[:10])

# H1-style check: <H1> count
# schema check - first JSON-LD block
schema_rows = [r for r in data if 'application/ld+json' in field(r,5)]
print('Schema sample:', field(schema_rows[0],5)[:200] if schema_rows else 'NONE')

# JSON-LD parse check for schema type
jsonld_types = []
for r in schema_rows:
    m = re.search(r'application/ld\+json', field(r,5))
    block = r[5]
    try:
        obj = json.loads(block)
        jsonld_types.append(obj.get('@type'))
    except Exception as e:
        jsonld_types.append('PARSE_ERROR')
print('JSON-LD @type counts:', Counter(jsonld_types).most_common())

# Check titles are unique
titles = [field(r,2) for r in data]
dup = [t for t,v in Counter(titles).items() if v>1]
print('Duplicate titles:', len(dup), dup[:10])

# title / meta length stats
def strip_tags(s):
    return re.sub(r'<[^>]+>', ' ', s)
def truncate(html):
    return re.sub(r'<[^>]+>', '', html).strip()

title_lens = [len(field(r,2)) for r in data]
meta_lens = [len(field(r,4)) for r in data]
print('Title len min/max/avg:', min(title_lens), max(title_lens), round(sum(title_lens)/len(title_lens),1))
print('Meta len min/max/avg:', min(meta_lens), max(meta_lens), round(sum(meta_lens)/len(meta_lens),1))
