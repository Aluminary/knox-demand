import csv, json
from collections import Counter

rows = list(csv.reader(open('audit_output.csv', encoding='utf-8')))
data = rows[1:]

def field(r, i):
    return r[i] if i < len(r) else ''

# Schema = has a JSON-LD block (schema col non-empty and parseable)
schema_present = 0
schema_types = Counter()
meta_missing = []
for r in data:
    s = field(r,5).strip()
    if s:
        schema_present += 1
        try:
            obj = json.loads(s)
            schema_types[obj.get('@type')] += 1
        except Exception:
            schema_types['UNPARSEABLE'] += 1
    else:
        meta_missing.append((r[0], field(r,2)))  # placeholder

print('Total pages:', len(data))
print('HTTP 200:', sum(1 for r in data if field(r,1)=='200'), ' of ', len(data))
print('Title present:', sum(1 for r in data if field(r,2).strip()), ' of ', len(data))
print('H1 present:', sum(1 for r in data if field(r,3).strip()), ' of ', len(data))
print('Meta description present:', sum(1 for r in data if field(r,4).strip()), ' of ', len(data))
print('JSON-LD present:', schema_present, ' of ', len(data))
print('Schema @type distribution:', schema_types.most_common())

# Pages with empty meta
meta_missing_real = [(r[0], field(r,4)) for r in data if not field(r,4).strip()]
print('Pages missing meta description:', len(meta_missing_real))
for s, m in meta_missing_real:
    print('   -', s, '| title:', m[:50])

# Title length stats
lens = [len(field(r,2)) for r in data]
print('Title len min/max/avg:', min(lens), max(lens), round(sum(lens)/len(lens),1))

# Meta len stats
mlens = [len(field(r,4)) for r in data if field(r,4).strip()]
print('Meta len min/max/avg (non-empty):', min(mlens), max(mlens), round(sum(mlens)/len(mlens),1) if mlens else 'n/a')
