import json

a = json.load(open('search-index.json'))['pages']
b = json.load(open('_audit/live_search-index.json'))['pages']
sa = {p['slug'] for p in a}
sb = {p['slug'] for p in b}
print('local', len(a), 'live', len(b))
print('local-only', len(sa - sb))
print('live-only', len(sb - sa))
print('sample live-only', list(sb - sa)[:10])
print('sample local-only', list(sa - sb)[:10])
print('identical sets:', sa == sb)