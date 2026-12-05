import json, os, re, collections

d = json.load(open('search-index.json'))
pages = d['pages']
print('entries', len(pages))
print('keys', sorted(pages[0].keys()))
slugs = [p['slug'] for p in pages]
print('unique slugs', len(set(slugs)), 'dups', len(slugs)-len(set(slugs)))
print('index.html count', slugs.count('index.html'))
prefixes = collections.Counter()
for s in slugs:
    prefixes[re.sub(r'\d+', '#', s)[:40]] += 1
print('patterns:')
for k, v in prefixes.most_common(20):
    print(v, k)
print('--- last 10 slugs:')
for s in slugs[-10:]:
    print(s)
print('--- non page* slugs:')
for s in slugs:
    if not s.startswith('page') and not s.endswith('.html') == False:
        pass
weird = [s for s in slugs if not re.match(r'^(index\.html|page\d{3}-.+\.html)$', s)]
print('nonstandard count', len(weird))
print(weird[:50])