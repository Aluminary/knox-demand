import json, sys
p = sys.argv[1] if len(sys.argv) > 1 else 'search-index.json'
d = json.load(open(p, encoding='utf-8'))
print('type', type(d).__name__)
if isinstance(d, dict):
    print('keys', list(d.keys())[:10])
    for k in list(d.keys())[:3]:
        print('sample', k, str(d[k])[:300])
elif isinstance(d, list):
    print('len', len(d))
    print(json.dumps(d[:2], indent=1)[:1200])
