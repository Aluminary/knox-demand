import json

with open('tools/search-index.json') as f:
    data = json.load(f)
pages = data.get('pages', [])
print('Total pages in index:', len(pages))
slugs = set()
for p in pages:
    slugs.add(p.get('slug',''))
print('Unique slugs:', len(slugs))
for s in sorted(slugs):
    print(s)
