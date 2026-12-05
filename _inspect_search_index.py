import json, os, glob

d = json.load(open('search-index.json'))
print('type', type(d))
if isinstance(d, dict):
    print('keys', len(d), list(d.keys())[:10])
    for k in list(d.keys())[:2]:
        print('KEY', k, 'TYPE', type(d[k]))
        print(json.dumps(d[k])[:800])
elif isinstance(d, list):
    print('len', len(d))
    print(json.dumps(d[:2], indent=1)[:1500])
print('html files', len(glob.glob('*.html')))
print('page* html', len(glob.glob('page*.html')))