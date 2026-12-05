import json, re, os, urllib.request
from collections import Counter

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
si = json.load(open('search-index.json'))
slugs = set(p['slug'] for p in si['pages'])
disk = set(f for f in os.listdir('.') if f.endswith('.html'))
real_disk = {f for f in disk if not f.startswith('_') and 'tmp' not in f.lower()}
missing = sorted(real_disk - slugs)
print('pages not in SI:', len(missing))

def get(path, timeout=25):
    try:
        req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read().decode('utf-8', 'replace')
    except Exception as e:
        return None, str(e)

print('\n=== sample of pages NOT in search index ===')
for p in missing[:12]:
    s, h = get(p)
    t = re.search(r'<title>(.*?)</title>', h, re.S).group(1).strip()[:80] if s and h and '<title>' in h else 'NO TITLE'
    print('  %-55s HTTP=%s  %s' % (p, s, t))

print('\n=== full crawl of the 479 unindexed pages (status + meta presence) ===')
stats = Counter()
titles = []
for p in missing:
    s, h = get(p)
    if s is None:
        stats['FETCH_FAIL'] += 1
        continue
    stats[s] += 1
    if s == 200 and h:
        t = re.search(r'<title>(.*?)</title>', h, re.S)
        titles.append(t.group(1).strip() if t else None)
        if not re.search(r'<meta[^>]+name=["\']description["\']', h, re.I):
            stats['NO_META'] += 1
        if '<h1' not in h.lower():
            stats['NO_H1'] += 1
        if 'application/ld+json' not in h:
            stats['NO_SCHEMA'] += 1
        if 'rel="canonical"' not in h.lower() and "rel='canonical'" not in h.lower():
            stats['NO_CANONICAL'] += 1
print(stats)

print('\n=== status of ALL 1171 real pages (full crawl) ===')
allpages = sorted(real_disk)
st = Counter()
for p in allpages:
    s, _ = get(p, timeout=20)
    st[s] += 1
print('total real pages:', len(allpages), 'status:', dict(st))

print('\n=== broken JSON-LD page06 detail ===')
s, h = get('page06-electrical.html')
for m in re.finditer(r'https://https://[^"\s\\]*', h):
    print('  broken URL:', m.group(0)[:160])
print('  count of broken URLs:', len(re.findall(r'https://https://', h)))
print('  contains 49ac77ed:', '49ac77ed' in h)

print('\n=== page08 vs index.html identity ===')
s1, h1 = get('page08-electrical.html')
s2, h2 = get('index.html')
print('  page08 len:', len(h1), ' index len:', len(h2))
print('  identical body:', re.sub(r'\s+', ' ', h1) == re.sub(r'\s+', ' ', h2))
print('  page08 contains "Tripped Breaker":', 'tripped breaker' in h1.lower())