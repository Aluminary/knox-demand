import json

d = json.load(open('content/search-index.json', encoding='utf-8'))
for p in d['pages']:
    if p['slug'] in ('page500-story-home-journey.html', 'page160_footwear-footwear-repair-services.html'):
        print(p['slug'], '|', p['title'], '|', p['description'][:120])
print('index', len(d['pages']))