import json

d = json.load(open('search-index.json'))
print('root type:', type(d).__name__)
if isinstance(d, dict):
    print('keys:', list(d)[:10])
    pages = d.get('pages', [])
else:
    pages = d
print('pages:', len(pages))
print('first:', pages[0] if pages else None)
print('last:', pages[-1] if pages else None)