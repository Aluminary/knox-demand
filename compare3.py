import json, os

base = 'C:/Users/Nathans first comput/knox'
all_slugs = set(open(base + '/all_slugs.txt', encoding='utf-8').read().splitlines())
print('all_slugs.txt total:', len(all_slugs))

si = json.load(open(base + '/search-index.json', encoding='utf-8'))
si_slugs = set(p.get('slug','').rstrip('.html') for p in si.get('pages', []))
print('search-index.json slugs:', len(si_slugs))

missing = sorted(all_slugs - si_slugs)
print('all_slugs but NOT in SI:', len(missing))
for s in missing:
    print('   MISSING:', s)
extra = sorted(si_slugs - all_slugs)
print('SI but NOT in all_slugs:', len(extra))
for s in extra[:20]:
    print('   EXTRA:', s)
