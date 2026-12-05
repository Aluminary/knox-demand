import json, os, sys

p = sys.argv[1] if len(sys.argv) > 1 else 'search-index.json'
d = json.load(open(p, encoding='utf-8'))
print('type:', type(d).__name__)
if isinstance(d, dict):
    print('keys:', list(d.keys())[:10])
    for k, v in list(d.items())[:2]:
        print('KEY', k, 'TYPE', type(v).__name__)
        print(json.dumps(v, indent=1)[:1000])
elif isinstance(d, list):
    print('len:', len(d))
    print(json.dumps(d[0], indent=1)[:1000])
