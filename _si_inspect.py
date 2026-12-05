import json, os

for p in ['search-index.json', 'content/search-index.json', 'knoxdemand/search-index.json']:
    try:
        with open(p, encoding='utf-8') as f:
            d = json.load(f)
        print(p, type(d).__name__, len(d))
        if isinstance(d, list):
            print('  first:', json.dumps(d[0], ensure_ascii=False)[:400] if d else None)
        elif isinstance(d, dict):
            print('  keys:', list(d)[:5])
            for k in list(d)[:1]:
                print('  sample:', json.dumps(d[k], ensure_ascii=False)[:400])
    except Exception as e:
        print(p, 'ERR', e)