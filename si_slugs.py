import json
si = json.load(open('C:/Users/Nathans first comput/search-index.json'))['pages']
print("=== search-index slugs (raw) ===")
for p in si:
    print(repr(p['slug']), "|", p.get('title','')[:40])
