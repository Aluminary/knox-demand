import json, os, re, collections, html as H

R = json.load(open('_audit_live_692.json'))
MISS = json.load(open('_audit_missing_394.json'))

print('=== 692 indexed pages ===')
tl = [len(r['title']) for r in R]
print('title length buckets:')
for lo, hi, label in [(0, 29, '<30'), (30, 39, '30-39'), (40, 49, '40-49'), (50, 60, '50-60'), (61, 999, '>60')]:
    print(f'  {label}: {sum(1 for x in tl if lo <= x <= hi)}')
print('shortest:', sorted(((len(r['title']), r['slug'], r['title']) for r in R))[:5])
print('longest:', sorted(((len(r['title']), r['slug'], r['title']) for r in R))[-5:])

def dupes(key):
    c = collections.Counter(r[key] for r in R if r.get(key))
    d = {k: v for k, v in c.items() if v > 1}
    print(f'{key}: {len(d)} duplicate values, {sum(d.values())} pages involved, max {max(d.values()) if d else 0}')
    for k, v in sorted(d.items(), key=lambda x: -x[1])[:8]:
        print(f'   {v}x {k[:100]}')
    return d

dupes('title')
dupes('h1')

print('\nmeta missing by group:')
miss = [r for r in R if not r.get('meta')]
print('total', len(miss))
for r in miss[:30]:
    print(' ', r['slug'], '|', r['title'][:80])
print('first 21 curated:', sum(1 for r in R if re.match(r'^page\d{2}-', r['slug'])))
print('generated pageNNN:', sum(1 for r in R if re.match(r'^page\d{3}_', r['slug'])))

print('\nschema combos:')
combos = collections.Counter(tuple(r.get('ld_types', [])) for r in R)
for k, v in combos.most_common(10):
    print(' ', v, k)
print('FAQ pages:', sum(1 for r in R if 'FAQPage' in r.get('ld_types', [])))
print('Article pages:', sum(1 for r in R if 'Article' in r.get('ld_types', [])))
print('Organization pages:', sum(1 for r in R if 'Organization' in r.get('ld_types', [])))
print('Breadcrumb pages:', sum(1 for r in R if 'BreadcrumbList' in r.get('ld_types', [])))

print('\n=== 394 missing source pages ===')
print('total', len(MISS), 'fallback', sum(1 for r in MISS if r['fallback']), 'statuses', collections.Counter(r['status'] for r in MISS))

print('\n=== local HTML classification ===')
files = [f for f in os.listdir('.') if f.endswith('.html')]
in_idx = set(p['slug'] for p in json.load(open('search-index.json'))['pages'])
temp = [f for f in files if f.startswith('_') or f.startswith('live_') or f in ('live_home.html','live_p01.html','live_p03.html','live_p19.html','live_page01.html')]
print('all html', len(files), 'temp-ish', len(temp))
real = [f for f in files if f not in temp]
print('non-temp', len(real), 'in index', sum(1 for f in real if f in in_idx), 'not in index', sum(1 for f in real if f not in in_idx))
notidx = sorted(f for f in real if f not in in_idx)
print('not in index sample:', notidx[:40])
print('count', len(notidx))
print('\n=== local about/glossary/home/page08 ===')
for f in ['about.html', 'glossary.html', 'home.html', 'page08-electrical.html']:
    if os.path.exists(f):
        t = open(f, encoding='utf-8', errors='replace').read()
        m = re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
        print(f, 'len', len(t), 'title=', re.sub(r'\s+', ' ', m.group(1)).strip()[:100] if m else None)