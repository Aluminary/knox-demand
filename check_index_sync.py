import json

local = json.load(open('search-index.json'))['pages']
live = json.load(open('/tmp/live_index.json'))['pages']
l_local = set(p['slug'] for p in local)
l_live = set(p['slug'] for p in live)
print('local index:', len(local), 'live index:', len(live))
print('local == live:', l_local == l_live)
print('only in local:', sorted(l_local - l_live)[:5])
print('only in live:', sorted(l_live - l_local)[:5])
