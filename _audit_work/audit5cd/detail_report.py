import json, os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
rows = [json.loads(l) for l in open(os.path.join(HERE, 'live_results.jsonl'), encoding='utf-8') if l.strip()]
by_slug = {r['slug']: r for r in rows}
titles = Counter(r.get('title', '') for r in rows)
h1s = Counter((r.get('h1') or [''])[0] for r in rows)

print('=== UNIQUE TITLES (count 1) ===')
uniq = [r for r in rows if titles[r.get('title','')] == 1]
print('count:', len(uniq))
for r in sorted(uniq, key=lambda x: x['slug']):
    t = r.get('title', '')
    h1 = (r.get('h1') or [''])[0]
    md = r.get('meta_desc') or ''
    print(f"{r['slug']:42s} {r.get('status')} | title({len(t)})={t[:90]}")
    print(f"    h1({len(h1)})={h1[:90]} | meta({len(md)})={md[:100]} | ld={r.get('ld_types')} badurl={r.get('ld_bad_url')} faq={r.get('faq_q')}")

print('\n=== DUPLICATE TITLE GROUPS ===')
groups = defaultdict(list)
for r in rows:
    groups[r.get('title','')].append(r)
dups = {t: rs for t, rs in groups.items() if len(rs) > 1}
print('groups:', len(dups), 'pages:', sum(len(v) for v in dups.values()))
for t, rs in sorted(dups.items(), key=lambda x: -len(x[1])):
    rs0 = rs[0]
    print(f"{len(rs):3d} | {t[:80]} | sample={rs0['slug']} | http={rs0.get('status')} | meta={len(rs0.get('meta_desc') or '')} | ld={rs0.get('ld_types')} | h1eq={rs0.get('h1',[''])[0]==t}")

print('\n=== FLAGS ===')
print('missing meta:', [r['slug'] for r in rows if not r.get('meta_desc')])
print('empty faq:', [r['slug'] for r in rows if r.get('faq_q') == 0])
print('bad url:', [r['slug'] for r in rows if r.get('ld_bad_url')])
print('no ld:', [r['slug'] for r in rows if r.get('ld_count', 0) == 0])
print('ld invalid:', [r['slug'] for r in rows if r.get('ld_invalid', 0) > 0])
print('breadcrumb:', [r['slug'] for r in rows if r.get('breadcrumb')])
print('title 50-60:', [(r['slug'], len(r['title'])) for r in rows if 50 <= len(r.get('title','')) <= 60])
print('title >60:', [(r['slug'], len(r['title']), r['title']) for r in rows if len(r.get('title','')) > 60])
print('h1 != title (unique-ish):', [(r['slug'], r.get('title')[:50], (r.get('h1') or [''])[0][:50]) for r in rows if r.get('h1') and r['h1'][0] != r.get('title')][:30])
print('h1 != title count:', sum(1 for r in rows if r.get('h1') and r['h1'][0] != r.get('title')))
print('article no image:', sum(1 for r in rows if 'Article' in (r.get('ld_types') or []) and not r.get('article_img')))
print('article no date:', sum(1 for r in rows if 'Article' in (r.get('ld_types') or []) and not r.get('article_date')))
print('faq with q:', [(r['slug'], r.get('faq_q')) for r in rows if r.get('faq_q')])