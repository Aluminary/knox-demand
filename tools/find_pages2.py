import json, sys

idx = json.load(open('content/search-index.json', encoding='utf-8'))
pages = idx['pages']
print('total', len(pages))
if len(sys.argv) > 1:
    q = sys.argv[1].lower()
    for p in pages:
        text = (p.get('title', '') + ' ' + ' '.join(p.get('keywords', [])) + ' ' + ' '.join(p.get('body_keywords', []))).lower()
        if q in text:
            print(p.get('id'), p.get('slug'), '|', p.get('title'))
else:
    for p in pages[:120]:
        print(p.get('id'), p.get('slug'), '|', p.get('title'))