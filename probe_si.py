import json, sys

d = json.load(open('search-index.json'))
pages = d.get('pages', d)
print('type:', type(pages).__name__)
print('count:', len(pages))
if isinstance(pages, dict):
    items = list(pages.values())
elif isinstance(pages, list):
    items = pages
else:
    items = []
print('first item:', json.dumps(items[0])[:300] if items else 'none')
