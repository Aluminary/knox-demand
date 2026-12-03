import json
d = json.load(open('.audit_scratch/search-index.json'))
print('type:', type(d))
if isinstance(d, dict):
    print('keys:', list(d.keys())[:10])
    for k in list(d.keys())[:5]:
        print(k, '->', repr(d[k])[:200])
elif isinstance(d, list):
    print('len:', len(d))
    print('item0:', repr(d[0])[:300])
    print('item1:', repr(d[1])[:300] if len(d)>1 else None)
