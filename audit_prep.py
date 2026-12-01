import os, json

base = 'C:/Users/Nathans first comput/knox'
print('=== knoxdemand ===')
d = os.path.join(base, 'knoxdemand')
if os.path.isdir(d):
    entries = sorted(os.listdir(d))
    print('count:', len(entries))
    for e in entries[:20]:
        print(' ', e)
    htmls = [e for e in entries if e.endswith('.html')]
    print('html count:', len(htmls))
else:
    print('NO knoxdemand dir')

print('=== search-index pages ===')
p = os.path.join(base, 'search-index.json')
d2 = json.load(open(p))
pages = d2['pages']
print('pages in index:', len(pages))
slugs = [x.get('slug') for x in pages]
print('sample slugs:', slugs[:5])
print('index json files:', [f for f in os.listdir(base) if 'index' in f])
