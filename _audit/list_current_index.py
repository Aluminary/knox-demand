import json

d = json.load(open('_audit/current_search-index.json'))['pages']
print('count:', len(d))
for p in sorted(d, key=lambda x: x['slug']):
    print(p['slug'], '|', p['title'][:70])