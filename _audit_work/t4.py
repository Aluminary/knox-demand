import json, csv, urllib.request
from collections import Counter

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))

def life():
    req = urllib.request.Request(BASE + '/search-index.json',
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36',
                 'Accept': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            d = json.loads(r.read().decode('utf-8'))
            return d.get('pages', []), r.status
    except Exception as e:
        return [], repr(e)

live, st = life()
print('live search-index status:', st, 'entries:', len(live) if isinstance(live, list) else live)

idx = json.load(open('search-index.json', encoding='utf-8'))['pages']
print('local index entries:', len(idx))
print('root html:', len(rows))
print('in index:', sum(1 for r in rows if r['in_local_index'] == 'yes'))
print('not in index:', sum(1 for r in rows if r['in_local_index'] == 'no'))

# index entries not served
served = {r['slug'] for r in rows if r['status'] == '200' and r['title'] and r['h1_count'] not in ('0',)}
print('index entries not found in crawl:', len({p['slug'] for p in idx} - {r['slug'] for r in rows}))

# missing meta
mm = [r for r in rows if r['meta_len'] == '0']
print('\n=== MISSING META (%d) ===' % len(mm))
for r in mm:
    print(r['slug'], '|', r['title'][:80])

# missing h1
mh = [r for r in rows if r['h1_count'] == '0']
print('\n=== MISSING H1 (%d) ===' % len(mh))
for r in mh:
    print(r['slug'], '|', r['title'][:80])

# bad url ld
bu = [r for r in rows if r['ld_bad_url'] not in ('0', '')]
print('\n=== JSON-LD MALFORMED URL (%d) ===' % len(bu))
print('sample:', [r['slug'] for r in bu[:10]])
print('indexed only:', sum(1 for r in bu if r['in_local_index'] == 'yes'))

# no ld
nl = [r for r in rows if r['ld_ok'] == '0' and r['ld_bad'] == '0']
print('\n=== NO JSON-LD (%d) ===' % len(nl))
print([r['slug'] for r in nl[:20]])

# no canonical
nc = [r for r in rows if r['canonical'] == '']
print('\nno canonical:', len(nc))

# duplicates among indexed pages (exclude homepage title)
idxrows = [r for r in rows if r['in_local_index'] == 'yes']
home = 'Knox Demand | Every Homeowner Question, Answered'
real = [r for r in idxrows if r['title'] != home]
c = Counter(r['title'] for r in real)
dups = [(t, n, [r['slug'] for r in real if r['title'] == t]) for t, n in c.items() if n > 1]
print('\n=== DUPLICATE TITLES AMONG %d REAL INDEXED PAGES: %d GROUPS ===' % (len(real), len(dups)))
for t, n, slugs in sorted(dups, key=lambda x: -x[1])[:12]:
    print(n, '|', t[:100])
    print('    ', slugs[:6])

# schema type distribution
tc = Counter()
for r in idxrows:
    for t in (r['ld_types'] or '').split(';'):
        if t:
            tc[t] += 1
print('\n=== SCHEMA TYPES (indexed pages) ===')
for t, n in tc.most_common(15):
    print(n, t)

# status of index entries that are homepage-shaped
homepage_like = [r['slug'] for r in idxrows if 'Every Homeowner Question' in r['h1'] and r['slug'] != 'index.html']
print('\nindexed pages with homepage H1:', len(homepage_like), homepage_like[:10])
