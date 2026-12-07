import json, os
p = 'content/search-index.json'
d = json.load(open(p, encoding='utf-8'))
print('top keys:', list(d.keys()) if isinstance(d, dict) else type(d))
pages = d.get('pages', d if isinstance(d, list) else [])
print('pages:', len(pages))
print('first:', json.dumps(pages[0], indent=1)[:1200])
print('keys union:', sorted({k for x in pages for k in x})[:40])
files = sorted(f for f in os.listdir('content') if f.endswith('.html'))
print('content html files:', len(files))
