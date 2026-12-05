import json
si = json.load(open('search-index.json', encoding='utf-8'))['pages']
for slug in ['page100_appliances-appliance-repairs-near-me.html', 'page101_repair-service-repair-service-checklist.html', 'page99_repair-service-repair-services.html', 'page100_doors-doors-repairs-near-me.html']:
    for p in si:
        if p['slug'] == slug:
            print(slug, '->', p['title'])
            break
    else:
        print(slug, '-> NOT IN SI')