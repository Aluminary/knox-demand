import json
d = json.load(open('content/search-index.json', encoding='utf-8'))
print('index pages:', len(d['pages']))
titles = [p.get('title', '') for p in d['pages']]
print('sample:', titles[:5])
print('last:', titles[-5:])