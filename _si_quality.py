import json, urllib.request, collections

UA={'User-Agent':'Mozilla/5.0'}
req=urllib.request.Request('https://5cd66aa1.knox-demand.pages.dev/search-index.json', headers=UA)
d=json.loads(urllib.request.urlopen(req, timeout=30).read())
pages=d['pages']
print('entries:', len(pages))
print('unique slugs:', len({p.get('slug') for p in pages}))
print('empty description:', sum(1 for p in pages if not (p.get('description') or '').strip()))
print('empty title:', sum(1 for p in pages if not (p.get('title') or '').strip()))
print('no keywords:', sum(1 for p in pages if not p.get('keywords')))
print('no body_keywords:', sum(1 for p in pages if not p.get('body_keywords')))
print('duplicate slugs:', [s for s,c in collections.Counter(p.get('slug') for p in pages).items() if c>1][:10])
print('types of keys:', collections.Counter(tuple(sorted(p.keys())) for p in pages))
