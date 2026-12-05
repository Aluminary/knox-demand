import json, re, os
from collections import Counter, defaultdict

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
d = json.load(open('_audit_live_1204.json'))
si = json.load(open('search-index.json'))

# ---- 1. full duplicate title table ----
tc = Counter(x['title'] for x in d)
print('=== DUPLICATE TITLES (top 25) ===')
for t, n in tc.most_common(25):
    if n > 1:
        ex = [x['page'] for x in d if x['title'] == t][:2]
        print('  x%-3d %-62s e.g. %s' % (n, t[:62], ex))

print('\ntotal pages with a duplicated title:', sum(n for t, n in tc.items() if n > 1))
print('distinct duplicated titles:', sum(1 for t, n in tc.items() if n > 1))
print('distinct titles total:', len(tc))

# ---- 2. broken JSON-LD URL pages ----
print('\n=== PAGES WITH BROKEN JSON-LD URL (https://https:// or stale 49ac77ed) ===')
broken = []
for x in d:
    try:
        import urllib.request
        req = urllib.request.Request(BASE + '/' + x['page'], headers={'User-Agent': 'Mozilla/5.0'})
        h = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
    except Exception:
        continue
    if 'https://https://' in h or '49ac77ed' in h:
        broken.append((x['page'], 'https://https://' in h, '49ac77ed' in h))
print('count:', len(broken))
for p, dbl, old in broken[:30]:
    print('  %-50s doublehttps=%s stale_host=%s' % (p, dbl, old))

# ---- 3. JSON-LD host on a normal article ----
print('\n=== NORMAL ARTICLE JSON-LD (page04) ===')
import urllib.request
req = urllib.request.Request(BASE + '/page04-hvac-filter.html', headers={'User-Agent': 'Mozilla/5.0'})
h = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
m = re.search(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', h, re.S)
print(m.group(1)[:900] if m else 'NONE')

# ---- 4. FAQPage-only pages ----
print('\n=== FAQPage-only / non-Article pages ===')
for x in d:
    types = set(x['schema_types'])
    if 'Article' not in types:
        print('  %-55s %s' % (x['page'], types))

# ---- 5. index coverage: real pages on disk not in SI ----
print('\n=== DISK vs SEARCH INDEX ===')
disk = set(f for f in os.listdir('.') if f.endswith('.html'))
slugs = set(p['slug'] for p in si['pages'])
real_disk = {f for f in disk if not f.startswith('_') and 'tmp' not in f.lower()}
print('SI pages:', len(slugs))
print('disk .html total:', len(disk), 'non-temp:', len(real_disk))
print('SI not on disk:', len(slugs - disk))
missing_from_si = sorted(real_disk - slugs)
print('real pages on disk NOT in SI:', len(missing_from_si))
for s in missing_from_si[:40]:
    print('   ', s)

# ---- 6. SI entries with duplicate/missing slug ----
print('\n=== SI integrity ===')
print('SI entries:', len(si['pages']))
print('duplicate slugs in SI:', [s for s, n in Counter(p['slug'] for p in si['pages']).items() if n > 1][:10])
print('entries missing slug:', sum(1 for p in si['pages'] if not p.get('slug')))
print('entries missing title:', sum(1 for p in si['pages'] if not p.get('title')))
print('entries missing description:', sum(1 for p in si['pages'] if not p.get('description')))
print('SI slugs ending / or .html:', sum(1 for s in slugs if s.endswith('/')) , sum(1 for s in slugs if s.endswith('.html')))
print('sample slugs:', list(sorted(slugs))[:5], '...', list(sorted(slugs))[-3:])