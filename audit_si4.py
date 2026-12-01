import json
d = json.load(open('search-index.json'))
print('keys:', list(d.keys()))
print('type:', type(d))
print('num keys:', len(d))
for k in d:
    v = d[k]
    print(k, type(v), len(v) if hasattr(v,'__len__') else '')
