import json, os, re, sys

root = r'C:\Users\Nathans first comput\knox'
with open(os.path.join(root, 'search-index.json'), encoding='utf-8') as f:
    si = json.load(f)
slugs = [p['slug'] for p in si['pages']]
print('index slugs:', len(slugs), 'unique:', len(set(slugs)))

html_files = sorted(f for f in os.listdir(root) if f.lower().endswith('.html') and not f.startswith('_'))
print('root html files (non-underscore):', len(html_files))
page_files = [f for f in html_files if re.match(r'page\d+.*\.html$', f, re.I) or f == 'index.html']
print('page*/index html:', len(page_files))

idx = set(slugs)
files = set(html_files)
print('in index but no local html:', len(idx - files))
for s in sorted(idx - files)[:20]:
    print('  MISSING', s)
print('local html not in index:', len(files - idx))
for s in sorted(files - idx)[:20]:
    print('  EXTRA', s)

# duplicate titles
from collections import Counter
c = Counter(p.get('title','') for p in si['pages'])
dups = {t:n for t,n in c.items() if n > 1}
print('duplicate title groups:', len(dups), 'pages in dup groups:', sum(dups.values()))
print('top dup groups:')
for t,n in sorted(dups.items(), key=lambda x: -x[1])[:10]:
    print(f'  {n:3d}  {t[:80]}')

# missing meta descriptions
miss = [p['slug'] for p in si['pages'] if not (p.get('description') or '').strip()]
print('index entries missing description:', len(miss))
short = [p['slug'] for p in si['pages'] if 150 > len(p.get('description') or '') >= 0]
print('index desc <150 chars:', len(short))