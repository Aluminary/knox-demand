import json, re, collections
T = json.load(open('audit_cron_text.json'))
R = json.load(open('audit_cron_full.json'))
print('text rows', len(T))
print('plain http', collections.Counter(r['plain_http'] for r in T))
print('html nofollow', collections.Counter(r['html_http'] for r in T))
print('html 308 slugs', [r['slug'] for r in T if r['html_http'] != 200])
print('plain final not same as plain', [r['slug'] for r in T if r['plain_final'] != r['slug'][:-5] if r['slug'].endswith('.html')][:10])
ws = sorted(r['words'] for r in T)
print('words min/median/p90/max', ws[0], ws[len(ws)//2], ws[int(len(ws)*0.9)], ws[-1])
print('words<150', sum(1 for r in T if r['words']<150), '<200', sum(1 for r in T if r['words']<200), '<300', sum(1 for r in T if r['words']<300))
c = collections.Counter(r['body_sha1'] for r in T)
dups = [(n, h) for h, n in c.items() if n > 1]
print('dup groups', len(dups), 'pages in dup groups', sum(n for n, h in dups), 'max group', max(n for n, h in dups))
for n, h in sorted(dups, reverse=True)[:15]:
    ex = [r['slug'] for r in T if r['body_sha1'] == h]
    print(f'  {n:2d}  {ex[0]}  |  {ex[1] if len(ex)>1 else ""}')
# meta lengths from full results
print('\nmeta lens', collections.Counter(r.get('meta_len', 0) for r in R if r.get('slug','').endswith('.html') or ' [' not in r.get('slug','')))
# si only plain records
si = json.load(open('content/search-index.json'))['pages']
siset = set(p['slug'] for p in si)
plain = {}
for r in R:
    s = r.get('slug','')
    if ' [' in s: continue
    if s.endswith('.html'): s = s[:-5]
    plain[s] = r
rows = [(s, plain.get(s[:-5] if s.endswith('.html') else s)) for s in siset]
print('\nsi meta length dist', collections.Counter(r.get('meta_len',0) for s,r in rows if r))
print('si no meta', [s for s,r in rows if r and r.get('meta_len')==0])
print('si title len range', min(r.get('title_len',0) for s,r in rows if r), max(r.get('title_len',0) for s,r in rows if r))
print('si title len <10', [s for s,r in rows if r and r.get('title_len',0)<10])
print('si h1 count', collections.Counter(r.get('h1_count') for s,r in rows if r))
print('si ld types', collections.Counter(tuple(r.get('ld_types',[])) for s,r in rows if r))
print('FAQ pages', [s for s,r in rows if r and 'FAQPage' in r.get('ld_types',[])])
print('Org top', [s for s,r in rows if r and 'Organization' in r.get('ld_types',[])])
print('Breadcrumb', [s for s,r in rows if r and any('Breadcrumb' in t for t in r.get('ld_types',[]))])
print('badhost si', [s for s,r in rows if r and r.get('bad_host')])
# non-si content pages
print('\nnon-si content pages')
for s in ['about','glossary','search','page08-electrical','page500-story-home-journey','page501-story-home-fixes-planting','dummy_check','live_home','live_p01','live_p03','live_p19','live_page01']:
    r = plain.get(s)
    print(s, '->', None if not r else (r.get('http'), r.get('status'), r.get('title','')[:60], r.get('meta_len'), r.get('h1_count'), r.get('bad_host'), r.get('ld_types')))