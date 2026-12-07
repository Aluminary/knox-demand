import json, os
for f in ['si.json','site_si.json','/tmp/si_live.json']:
    if not os.path.exists(f):
        print(f, 'MISSING'); continue
    try:
        d = json.load(open(f))
    except Exception as e:
        print(f, 'JSON ERROR', e); continue
    print('==', f, type(d).__name__, len(d))
    if isinstance(d, dict):
        print(' keys:', list(d.keys())[:10])
        for k in list(d.keys())[:1]:
            print(' sample key:', k, '->', json.dumps(d[k])[:300])
        pages = d.get('pages') or d.get('entries') or []
        print(' pages len:', len(pages))
        if pages:
            print(' page sample:', json.dumps(pages[0])[:500])
            print(' slugs sample:', [str(p.get('slug') or p.get('url') or '') for p in pages[:5]])
    elif isinstance(d, list) and d:
        print(' page sample:', json.dumps(d[0])[:500])
        print(' keys:', list(d[0].keys()))