import json, os

p = 'tools/site_audit.json'
d = json.load(open(p, encoding='utf-8'))
print('type', type(d))
if isinstance(d, dict):
    print('keys', list(d.keys())[:20])
    for k, v in list(d.items())[:3]:
        print('---', k, type(v))
        print(json.dumps(v, indent=1)[:1500])
elif isinstance(d, list):
    print('len', len(d))
    print(json.dumps(d[:3], indent=1)[:2000])