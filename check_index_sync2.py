import json

local = json.load(open('search-index.json'))['pages']
live = json.load(open('knox/live_search-index.json'))['pages']
l1 = set(p['slug'] for p in local)
l2 = set(p['slug'] for p in live)
print('local index entries:', len(local), ' live index entries:', len(live))
print('identical slug sets:', l1 == l2)
print('only in local:', sorted(l1 - l2))
print('only in live:', sorted(l2 - l1))
