import json, sys
si = json.load(open('search-index.json', encoding='utf-8'))
print('top type:', type(si).__name__)
if isinstance(si, dict):
    print('top keys:', list(si)[:10])
    pages = si.get('pages', [])
else:
    pages = si
print('pages:', len(pages))
if pages:
    print('sample:', json.dumps(pages[0], ensure_ascii=False)[:500])
    slugs = [p.get('slug') for p in pages]
    print('unique slugs:', len(set(slugs)))