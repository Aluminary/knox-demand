import json, re, collections
T = json.load(open('audit_cron_text.json'))
D = json.load(open('content/search-index.json'))
pages = D['pages'] if isinstance(D, dict) and 'pages' in D else D
si = {p['slug']: p for p in pages}
def num(s):
    m = re.match(r'page(\d+)', s)
    return int(m.group(1)) if m else 0
print('total', len(T))
for lo, hi in [(0,100),(100,200),(200,300),(300,400),(400,500),(500,692)]:
    sub = [r for r in T if lo <= num(r['slug']) < hi]
    if not sub: continue
    print(f'pages {lo:3d}-{hi-1:3d}: n={len(sub):3d} unique_titles={len(set(r["title"] for r in sub)):3d} avg_words={sum(r["words"] for r in sub)//len(sub):3d} dup_body={sum(1 for h,n in collections.Counter(r["body_sha1"] for r in sub).items() if n>1)}')
# generic titles
tc = collections.Counter(r['title'] for r in T)
print('\ntop titles')
for t,n in tc.most_common(25):
    print(f'{n:3d}  {t[:90]}')
# pages with unique titles vs generic
print('\nunique title count', len(tc), 'dup pages', sum(n for t,n in tc.items() if n>1))
# word count by generic vs unique
gen = {t for t,n in tc.items() if n>1}
print('pages with generic title', sum(1 for r in T if r['title'] in gen))
print('avg words generic', sum(r['words'] for r in T if r['title'] in gen)//max(1,sum(1 for r in T if r['title'] in gen)))
print('avg words unique-title', sum(r['words'] for r in T if r['title'] not in gen)//max(1,sum(1 for r in T if r['title'] not in gen)))
# 100+ pages titles
print('\npage100+ unique titles', len(set(r['title'] for r in T if num(r['slug'])>=100)))
print('page100+ total', sum(1 for r in T if num(r['slug'])>=100))
print('page01-99 total', sum(1 for r in T if num(r['slug'])<100), 'unique titles', len(set(r['title'] for r in T if num(r['slug'])<100)))