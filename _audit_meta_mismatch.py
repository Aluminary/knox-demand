import json
D = json.load(open('content/search-index.json'))
pages = D['pages']
R = json.load(open('audit_cron_full.json'))
plain = {}
for r in R:
    s = r.get('slug','')
    if ' [' in s: continue
    k = s[:-5] if s.endswith('.html') else s
    if k not in plain: plain[k] = r
print('title/meta mismatches:')
for p in pages:
    s = p['slug']
    k = s[:-5] if s.endswith('.html') else s
    r = plain.get(k)
    if not r: continue
    if r.get('title') and p.get('title') and r['title'] != p['title']:
        print('TITLE', s, '| index:', p['title'][:90], '| live:', r['title'][:90])
    if r.get('meta') and p.get('description') and r['meta'] != p['description']:
        print('META', s, '| index:', p['description'][:90], '| live:', r['meta'][:90])
print('\nnon-si content files:')
import os
files = set(f[:-5] if f.endswith('.html') else f for f in os.listdir('content') if f.endswith('.html'))
siset = set(s[:-5] if s.endswith('.html') else s for s in (p['slug'] for p in pages))
print(sorted(files - siset))
print('\ndouble-html files:', [f for f in os.listdir('content') if f.endswith('.html.html')])