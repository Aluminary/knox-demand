import json, os, re
from collections import Counter

root = r'C:\Users\Nathans first comput\knox'
with open(os.path.join(root, 'search-index.json'), encoding='utf-8') as f:
    si = json.load(f)
idx = {p['slug'] for p in si['pages']}

html_files = sorted(f for f in os.listdir(root) if f.lower().endswith('.html') and not f.startswith('_'))
pages = [f for f in html_files if f == 'index.html' or re.match(r'^page\d+.*\.html$', f, re.I)]
extra = [f for f in pages if f not in idx]
print('page files:', len(pages), 'indexed:', len(idx), 'extras:', len(extra))
print('\nextra by prefix:')
for f in sorted(extra)[:40]:
    print(' ', f)
print('...')
print('last 20 extras:')
for f in sorted(extra)[-20:]:
    print(' ', f)

# index prefixes
pref = Counter(re.sub(r'page\d+', 'pageN', s) for s in idx)
print('\nindex prefixes sample:', list(pref)[:5])
print('index max page number:', max(int(m.group(1)) for s in idx for m in [re.match(r'^page(\d+)', s)] if m))