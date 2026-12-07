import json
d = json.load(open('search-index.json', encoding='utf-8'))
pages = d['pages']
print('pages', len(pages))
print('keys', list(pages[0].keys()))
slugs = [p.get('slug') for p in pages]
print('unique slugs', len(set(slugs)))
print('first5', slugs[:5])
print('last5', slugs[-5:])
