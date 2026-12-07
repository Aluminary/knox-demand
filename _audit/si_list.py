import json, collections
d = json.load(open('search-index.json'))
pages = d['pages']
print('n pages:', len(pages))
print('sample keys:', sorted(pages[0].keys()))
slugs = [p.get('slug','') for p in pages]
print('unique slugs:', len(set(slugs)))
print('non-html slugs:', [s for s in slugs if not s.endswith('.html')][:10])
print('first 5:', slugs[:5])
print('last 5:', slugs[-5:])
# extensions
ext = collections.Counter(s.rsplit('.',1)[-1] if '.' in s else 'none' for s in slugs)
print('ext:', ext)