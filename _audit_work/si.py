import json, os, glob
d = json.load(open('search-index.json'))
pages = d.get('pages', [])
print('search-index pages:', len(pages))
slugs = [p.get('slug') for p in pages]
print('unique:', len(set(slugs)))
print('first:', slugs[:5])
print('last:', slugs[-5:])
content = set(os.path.basename(x) for x in glob.glob('content/*.html'))
si = set(slugs)
print('content/*.html:', len(content))
print('si - content:', len(si - content), sorted(si - content)[:20])
print('content - si:', len(content - si), sorted(content - si)[:40])
