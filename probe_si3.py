import json
d = json.load(open('search-index.json'))
pages = d.get('pages', d)
items = pages if isinstance(pages, list) else list(pages.values())
# sample slugs
seen = set()
for p in items[:20]:
    s = p.get('slug')
    print(s)
    seen.add(s)
print('unique so far:', len(seen))
# any with slashes?
slash = [s for s in seen if '/' in s]
print('with slash:', slash)
# non-html
bad = [s for s in seen if not s.endswith('.html')]
print('non-html:', bad)
