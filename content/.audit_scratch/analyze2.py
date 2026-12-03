import json
d = json.load(open('.audit_scratch/search-index.json'))
pages = d['pages']
print('num pages:', len(pages))
print('keys of first:', list(pages[0].keys()))
print()
for p in pages[:8]:
    print(p)
print('...')
for p in pages[-3:]:
    print(p)
# slugs
slugs = [p.get('slug') for p in pages]
print()
print('unique slugs:', len(set(slugs)))
print('duplicates:', len(slugs)-len(set(slugs)))
# check for html extension vs no-extension
print('slash slugs:', sum(1 for s in slugs if '/' in s))
print('html slugs:', sum(1 for s in slugs if s.endswith('.html')))
