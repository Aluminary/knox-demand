import json
si = json.load(open('C:/Users/Nathans first comput/search-index.json'))['pages']
si_slugs = set(p['slug'].replace('.html','') for p in si)

live = set(l.strip() for l in open('C:/Users/Nathans first comput/knox/all_slugs.txt') if l.strip())

print("search-index entries:", len(si_slugs))
print("live slugs:", len(live))
print("search-index slugs NOT live:", sorted(si_slugs - live) if si_slugs - live else "NONE - all 21 are live")
print("live slugs not in search-index:", len(live - si_slugs))
print()
print("Missing from search-index (sample of 15):")
for s in sorted(live - si_slugs)[:15]:
    print("  ", s)
