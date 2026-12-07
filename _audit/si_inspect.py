import json, sys
p = sys.argv[1] if len(sys.argv) > 1 else 'search-index.json'
d = json.load(open(p))
print('type:', type(d).__name__)
if isinstance(d, dict):
    print('keys:', len(d), list(d.keys())[:10])
    for k in list(d.keys())[:2]:
        print(repr(k)[:200], '=>', repr(d[k])[:300])
elif isinstance(d, list):
    print('n:', len(d))
    print(json.dumps(d[0], indent=1)[:1200])