import json, sys

def show(path):
    d = json.load(open(path, encoding='utf-8'))
    pages = d.get('pages', d) if isinstance(d, dict) else d
    print('FILE', path, 'TYPE', type(d).__name__, 'PAGES', len(pages))
    if isinstance(pages, dict):
        pages = list(pages.values())
    slugs = [p.get('slug') for p in pages]
    print('unique slugs:', len(set(slugs)), 'empty:', sum(1 for s in slugs if not s))
    print('first 10:', slugs[:10])
    print('last 5:', slugs[-5:])
    # urls if present
    for key in ('url','path','link'):
        if key in pages[0]:
            print('URL FIELD', key, pages[0][key])

for p in sys.argv[1:]:
    show(p)
