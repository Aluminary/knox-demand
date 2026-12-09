import json
d = json.load(open('content/search-index.json', encoding='utf-8'))
print("top keys:", list(d.keys()))
pages = d['pages']
print("pages:", len(pages))
print("first:", json.dumps(pages[0], indent=1)[:500])
slugs = {p.get('slug') for p in pages}
for f in ['page88_fabric-fabric-repair-tips.html','page92_fabric-fabric-repair-checklist.html','page96_fabric-fabric-repair-guide.html']:
    print(f, "in index:", f in slugs)