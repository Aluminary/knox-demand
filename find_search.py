import json

with open('C:/Users/Nathans first comput/knox/search-index.json', encoding='utf-8') as f:
    data = json.load(f)
for p in data['pages']:
    if 'search' in p['slug'].lower() or 'search' in p.get('title', '').lower():
        print(json.dumps(p, indent=2))
