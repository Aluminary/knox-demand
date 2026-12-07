import json

for f in ['search-index.json', '_audit/live_search-index.json']:
    d = json.load(open(f))['pages']
    slugs = {p['slug'] for p in d}
    print(f, len(d))
    for s in ['page08-hvac-filter.html', 'page08.html', 'page18-winterize.html', 'search.html']:
        print(' ', s, s in slugs)