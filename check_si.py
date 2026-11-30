import json
si = json.load(open('C:/Users/Nathans first comput/search-index.json'))['pages']
si_slugs = set(p['slug'].replace('.html','') for p in si)
print("search-index entries:", len(si_slugs))
live = set(l.strip() for l in open('C:/Users/Nathans first comput/knox/all_slugs.txt') if l.strip())
print("live slugs:", len(live))
missing = [s for s in si_slugs if s not in live]
print("search-index slugs NOT live:", missing if missing else "NONE - all 21 are live")
print("live slugs not in search-index:", len(live - si_slugs))
