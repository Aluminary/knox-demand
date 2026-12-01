import csv
from collections import Counter

rows = list(csv.reader(open('audit_output.csv', encoding='utf-8')))
data = rows[1:]
lens = Counter()
parsed = []
for r in data:
    s = r[5]
    lens[len(s)] += 1
    try:
        obj = __import__('json').loads(s)
        parsed.append(obj)
    except Exception:
        parsed.append(None)

print('schema length distribution:', dict(sorted(lens.items())))
print('rows with non-empty schema content:', sum(1 for p in parsed if p is not None))

# count valid JSON-LD with @type
valid = [p for p in parsed if p is not None]
print('valid JSON-LD:', len(valid))
from collections import Counter as C
print('JSON-LD @type:', C((p.get('@type') if p else None) for p in valid).most_common())

# rows where schema content is empty or very short
short = [r[0] for r in data if len(r[5]) < 100]
print('schema <100 chars:', len(short), short[:10])
