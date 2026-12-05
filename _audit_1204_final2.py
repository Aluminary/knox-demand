import json, re, os, pickle, csv
from collections import Counter

CACHE = '_pages_1204.pkl'
texts = pickle.load(open(CACHE, 'rb'))
si = json.load(open('search-index.json'))
slugset = set(p['slug'] for p in si['pages'])

def body_text(h):
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
    h = re.sub(r'(?s)<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', h).strip()

def title(h):
    m = re.search(r'<title>(.*?)</title>', h, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

def meta(h):
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']', h, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

def h1(h):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S | re.I)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(1))).strip() if m else ''

def schema(h):
    return len(re.findall(r'application/ld\+json', h))

home = body_text(texts.get('index.html', ''))
rows = []
for p in sorted(texts):
    h = texts[p]
    b = body_text(h)
    rows.append({
        'page': p, 'http': 200, 'title': title(h), 'h1': h1(h),
        'meta_len': len(meta(h)), 'meta_present': bool(meta(h)),
        'schema_blocks': schema(h), 'canonical': 'rel="canonical"' in h.lower(),
        'in_search_index': p in slugset,
        'homepage_duplicate': b == home and p != 'index.html',
        'broken_jsonld_url': 'https://https://' in h or '49ac77ed' in h,
    })

with open('_audit_full_1204.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

print('rows:', len(rows))
print('\n=== broken JSON-LD URL breakdown ===')
br = [r for r in rows if r['broken_jsonld_url']]
print('total pages with broken URL:', len(br))
print('  of which homepage duplicates:', sum(1 for r in br if r['homepage_duplicate']))
print('  real (non-duplicate) pages:', sum(1 for r in br if not r['homepage_duplicate']))
print('  real broken pages:', [r['page'] for r in br if not r['homepage_duplicate']])

print('\n=== in SI vs not ===')
print('in SI:', sum(1 for r in rows if r['in_search_index']))
print('not in SI:', sum(1 for r in rows if not r['in_search_index']))
print('not in SI and not homepage dup:', sum(1 for r in rows if not r['in_search_index'] and not r['homepage_duplicate']))
print('\nnon-SI non-duplicate pages:')
print([r['page'] for r in rows if not r['in_search_index'] and not r['homepage_duplicate']][:20])

print('\n=== meta/h1/schema across all 1171 ===')
print('no meta:', sum(1 for r in rows if not r['meta_present']))
print('no H1:', sum(1 for r in rows if not r['h1']))
print('no schema:', sum(1 for r in rows if r['schema_blocks'] == 0))
print('no canonical:', sum(1 for r in rows if not r['canonical']))
print('meta <150:', sum(1 for r in rows if 0 < r['meta_len'] < 150))
print('meta 150-160:', sum(1 for r in rows if 150 <= r['meta_len'] <= 160))
print('title <50:', sum(1 for r in rows if len(r['title']) < 50))
print('distinct titles:', len(set(r['title'] for r in rows)))