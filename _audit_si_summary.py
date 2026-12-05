import json, re, collections
R = json.load(open('audit_cron_full.json'))
D = json.load(open('content/search-index.json'))
pages = D['pages'] if isinstance(D, dict) and 'pages' in D else D
si = {p['slug']: p for p in pages if p.get('slug')}
# Build map plain slug -> record (prefer plain, not [html])
by_slug = {}
for r in R:
    s = r.get('slug','')
    base = s.split(' [')[0]
    by_slug.setdefault(base, r)
print('si', len(si), 'unique plain records', len(by_slug))
# Only si pages
rows = []
for slug in si:
    r = by_slug.get(slug[:-5] if slug.endswith('.html') else slug)
    if not r:
        rows.append((slug, None, 'NO RECORD'))
    else:
        rows.append((slug, r, r.get('status','')))
print('missing record', sum(1 for _,r,_ in rows if r is None))
print('http', collections.Counter(r.get('http') if r else None for _,r,_ in rows))
print('issues')
c = collections.Counter()
for _,r,_ in rows:
    if not r: continue
    for i in re.split(r'; ', r.get('issues','')):
        if i: c[i] += 1
print(c)
print('\nld types', collections.Counter(tuple(r.get('ld_types',[])) if r else () for _,r,_ in rows))
print('no meta', [(s, r.get('title','')[:50]) for s,r,_ in rows if r and r.get('meta_len')==0])
print('\nno h1', [(s, r.get('http')) for s,r,_ in rows if r and r.get('h1_count')==0])
print('\nbadhost')
for s,r,_ in rows:
    if r and r.get('bad_host'): print(' ', s, r['bad_host'], r.get('title','')[:60])
# title uniqueness among si
tc = collections.Counter(r.get('title') if r else 'NORECORD' for _,r,_ in rows)
dups = {t:n for t,n in tc.items() if n>1}
print('\nunique titles', len(tc), 'of', len(rows))
print('duplicate title groups', len(dups), 'pages in dup groups', sum(dups.values()))
for t,n in sorted(dups.items(), key=lambda x:-x[1])[:25]:
    print(f'  {n:3d}  {t[:80]}')
# h1 uniqueness
hc = collections.Counter(r.get('h1') if r else '' for _,r,_ in rows)
print('\nunique h1', len(hc), 'dup groups', sum(1 for n in hc.values() if n>1), 'pages in dups', sum(n for n in hc.values() if n>1))
# schema types among si
print('\nschema combos', collections.Counter(tuple(r.get('ld_types',[])) if r else () for _,r,_ in rows))
# search index metadata vs live
mismatch_t = mismatch_m = 0
examples=[]
for slug in si:
    r = by_slug.get(slug[:-5] if slug.endswith('.html') else slug)
    if not r: continue
    p = si[slug]
    if r.get('title') and p.get('title') and r['title'] != p['title']:
        mismatch_t += 1
        if len(examples)<10: examples.append((slug, p.get('title','')[:50], r['title'][:50]))
    if r.get('meta') and p.get('description') and r['meta'] != p['description']:
        mismatch_m += 1
print('\nsearch index title mismatches', mismatch_t, 'meta mismatches', mismatch_m)
print('examples', examples)
# non-si content
import os
files = set(f[:-5] for f in os.listdir('content') if f.endswith('.html'))
missing = sorted(files - set(s[:-5] if s.endswith('.html') else s for s in si))
print('\ncontent not in si', len(missing), missing)
# broken double-html live check
for f in ['page500-story-home-journey.html.html','page501-story-home-fixes-planting.html.html']:
    print(f, 'exists local', f in __import__('os').listdir('content'))