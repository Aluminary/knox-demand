import json, os, re, collections

d = json.load(open('search-index.json', encoding='utf-8'))
pages = d['pages']
slugs = [p['slug'] for p in pages]
print('pages:', len(pages), 'unique:', len(set(slugs)))
nonpage = [s for s in slugs if not re.match(r'^page\d', s)]
print('non-page slugs:', len(nonpage))
for s in nonpage: print('  ', s)
nums = sorted(int(re.match(r'^page(\d+)', s).group(1)) for s in slugs if re.match(r'^page(\d+)', s))
print('page nums:', min(nums), '-', max(nums), 'count:', len(nums))
print('missing in range 1..max:', [n for n in range(1, max(nums)+1) if n not in set(nums)][:50])
root = {f for f in os.listdir('.') if f.endswith('.html') and os.path.isfile(f)}
content = {f for f in os.listdir('content') if f.endswith('.html') and os.path.isfile('content/'+f)}
print('root html:', len(root), 'content html:', len(content))
print('index slugs not in root:', [s for s in slugs if s not in root][:20])
print('root not indexed:', len(root - set(slugs)))
print('sample root not indexed:', sorted(root - set(slugs))[:30])
# check duplicates in content
print('content html not indexed:', len(content - set(slugs)), sorted(content - set(slugs))[:20])
