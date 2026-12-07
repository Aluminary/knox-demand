import json, sys

for path in sys.argv[1:]:
    try:
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
    except Exception as e:
        print(path, 'ERR', e)
        continue
    pages = d.get('pages', d) if isinstance(d, dict) else d
    print('===', path, 'pages:', len(pages))
    if pages:
        print('first:', json.dumps(pages[0])[:500])
        print('last:', json.dumps(pages[-1])[:300])
        slugs = [p.get('slug') for p in pages]
        print('unique slugs:', len(set(slugs)))
        print('has index.html:', 'index.html' in slugs)
        print('has page01:', 'page01-afford.html' in slugs)
        print('keys:', sorted(pages[0].keys()))
    if isinstance(d, dict):
        print('top keys:', list(d.keys()))