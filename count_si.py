import json, sys
d = json.load(open('search-index.json'))
pages = d.get('pages', [])
print('total pages in search-index.json:', len(pages), file=sys.stderr)
print('keys:', list(d.keys()), file=sys.stderr)
print('sample:', json.dumps(pages[0])[:300], file=sys.stderr)
