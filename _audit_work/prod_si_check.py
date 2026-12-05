import json, urllib.request, os
BASE = 'https://knox-demand.pages.dev'
req = urllib.request.Request(BASE + '/search-index.json', headers={'User-Agent': 'Mozilla/5.0'})
d = json.loads(urllib.request.urlopen(req, timeout=30).read().decode('utf-8'))
pages = d.get('pages', [])
print('prod search-index pages:', len(pages))
print('first:', pages[0]['slug'] if pages else None)
print('last:', pages[-1]['slug'] if pages else None)
print('has about:', any(p['slug'] == 'about.html' for p in pages))
print('has glossary:', any(p['slug'] == 'glossary.html' for p in pages))
print('has page08:', any(p['slug'] == 'page08-electrical.html' for p in pages))
print('has search:', any(p['slug'] == 'search.html' for p in pages))
repo = {f for f in os.listdir('content') if f.endswith('.html')}
si = {p['slug'] for p in pages}
print('repo content html:', len(repo))
print('repo not in prod index:', len(repo - si))
print('prod index not in repo:', len(si - repo))
print('sample repo not in index:', sorted(repo - si)[:20])
