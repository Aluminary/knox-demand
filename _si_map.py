import json, os, re, collections
base = os.getcwd()
d = json.load(open('search-index.json', encoding='utf-8'))
pages = d['pages']
slugs = [p['slug'] for p in pages]
print('si pages', len(slugs), 'unique', len(set(slugs)))
print('extensions', collections.Counter(os.path.splitext(s)[1] for s in slugs))
print('non-pageNN slugs:')
for s in slugs:
    if not re.match(r'^page\d{3}_', s) and s not in ('index.html',):
        print('  ', s)
local = sorted(f for f in os.listdir(base) if f.endswith('.html'))
print('root html', len(local))
print('root non-page:', [f for f in local if not re.match(r'^page\d{3}_', f)])
print('si slugs missing from root:', [s for s in slugs if s not in local][:20], 'count', len([s for s in slugs if s not in local]))
print('root not in si:', len([f for f in local if f not in set(slugs)]))
print('sample root not si:', [f for f in local if f not in set(slugs)][:20])
