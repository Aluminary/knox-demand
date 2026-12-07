import json, urllib.request

for host in ['a2d8cfc8', '5cd66aa1', 'e70725fe']:
    try:
        req = urllib.request.Request(f'https://{host}.knox-demand.pages.dev/search-index.json', headers={'User-Agent': 'Mozilla/5.0'})
        d = json.load(urllib.request.urlopen(req, timeout=30))
        print(host, 'pages:', len(d.get('pages', [])), 'first:', d['pages'][0]['slug'] if d.get('pages') else None)
    except Exception as e:
        print(host, 'ERR', repr(e))