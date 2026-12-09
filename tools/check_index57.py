import json
d = json.load(open('content/search-index.json', encoding='utf-8'))
for p in d['pages']:
    if p['slug'] in ('page88_fabric-fabric-repair-tips.html','page92_fabric-fabric-repair-checklist.html','page96_fabric-fabric-repair-guide.html'):
        print(p['slug'], '|', p['title'][:70], '|', p['description'][:90])
print("count field:", d.get('count'), "len:", len(d['pages']))