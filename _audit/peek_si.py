import json, sys, os

path = sys.argv[1] if len(sys.argv) > 1 else 'search-index.json'
try:
    with open(path, encoding='utf-8') as f:
        d = json.load(f)
    pages = d.get('pages', [])
    print('si_file:', path, 'pages:', len(pages))
    print('sample:', [p.get('slug') for p in pages[:5]])
    print('keys:', sorted(pages[0].keys()) if pages else None)
except Exception as e:
    print('ERR', repr(e))
