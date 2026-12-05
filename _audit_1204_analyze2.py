import json, re, urllib.request, html as htmlmod
from collections import Counter

d = json.load(open('_audit_live_1204.json'))
BASE = 'https://5cd66aa1.knox-demand.pages.dev'

print('=== pages with NO_META raw check ===')
for p in ['page01-afford.html', 'page04-hvac-filter.html', 'page16-pipe.html', 'search.html', 'about.html']:
    try:
        req = urllib.request.Request(BASE + '/' + p, headers={'User-Agent': 'Mozilla/5.0'})
        b = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
    except Exception as e:
        print(p, 'ERR', e); continue
    m = re.search(r'<meta[^>]*description[^>]*>', b, re.I)
    print('\n---', p, '---')
    print('META TAG:', m.group(0)[:300] if m else 'NONE FOUND')
    m2 = re.search(r'<meta[^>]*name=[\'"]{0,1}description[\'"]', b, re.I)
    print('name=desc count:', len(re.findall(r'name\s*=\s*[\'"]description[\'"]', b, re.I)))
    print('has canonical:', bool(re.search(r'rel=["\']canonical["\']', b, re.I)))
    print('canonical:', (re.search(r'<link[^>]*rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', b, re.I).group(1) if re.search(r'<link[^>]*rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', b, re.I) else 'NONE'))
    print('og:url:', (re.search(r'property=["\']og:url["\'][^>]*content=["\'](.*?)["\']', b, re.I).group(1) if re.search(r'property=["\']og:url["\'][^>]*content=["\'](.*?)["\']', b, re.I) else 'NONE'))
    # title
    print('TITLE:', re.search(r'<title>(.*?)</title>', b, re.S).group(1)[:100] if re.search(r'<title>(.*?)</title>', b, re.S) else 'NONE')

print('\n\n=== schema type combos ===')
combos = Counter(tuple(sorted(x['schema_types'])) for x in d)
for c, n in combos.most_common():
    print('  %-50s %d' % (' + '.join(c), n))

print('\n=== duplicate/short titles ===')
tc = Counter(x['title'] for x in d)
for t, n in tc.most_common(8):
    if n > 1:
        print('  x%d %r' % (n, t[:90]))
print('\npages with homepage title:', [x['page'] for x in d if x['title'] and 'every homeowner question, answered' in x['title'].lower()])

print('\n=== HTTP status dist ===')
print(Counter(x['http'] for x in d))

print('\n=== search-index vs files ===')
import os
si = json.load(open('search-index.json'))
slugs = set(p['slug'] for p in si['pages'])
disk = set(f for f in os.listdir('.') if f.endswith('.html'))
print('SI pages:', len(slugs), 'disk html:', len(disk))
print('in SI but not on disk:', len(slugs - disk))
for s in list(slugs - disk)[:15]:
    print('   SI-only:', s)
print('on disk but not in SI:', len(disk - slugs))
for s in sorted(disk - slugs)[:25]:
    print('   disk-only:', s)