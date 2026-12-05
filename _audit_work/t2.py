import json
d = json.load(open('search-index.json', encoding='utf-8'))
print('keys:', list(d.keys())[:10])
pages = d['pages']
print('pages:', len(pages))
print('first:', json.dumps(pages[0], indent=1)[:900])
print('last:', json.dumps(pages[-1], indent=1)[:400])
slugs = [p.get('slug') for p in pages]
print('unique slugs:', len(set(slugs)))
print('sample slugs:', slugs[:10])
print('with .html:', sum(1 for s in slugs if s and s.endswith('.html')))
