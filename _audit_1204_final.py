import json, re, os, hashlib, pickle
from collections import Counter

CACHE = '_pages_1204.pkl'
texts = pickle.load(open(CACHE, 'rb'))
si = json.load(open('search-index.json'))
slugs = [p['slug'] for p in si['pages']]
slugset = set(slugs)

def body_text(h):
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
    h = re.sub(r'(?s)<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', h).strip()

def title(h):
    m = re.search(r'<title>(.*?)</title>', h, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else None

def meta(h):
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S | re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']', h, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else None

def h1(h):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S | re.I)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(1))).strip() if m else None

def schema(h):
    return len(re.findall(r'application/ld\+json', h))

print('=== SEARCH INDEX COVERAGE ===')
print('SI entries:', len(slugs), 'unique slugs:', len(set(slugs)))
si_texts = [body_text(texts.get(s, '')) for s in slugs]
print('SI pages missing from cache:', sum(1 for t in si_texts if not t))
print('SI unique bodies:', len(set(si_texts)))
print('SI pages duplicating another SI page:', sum(1 for t in si_texts if si_texts.count(t) > 1))
print('SI missing meta description:', sum(1 for s in slugs if not meta(texts.get(s, ''))))
print('SI missing H1:', sum(1 for s in slugs if not h1(texts.get(s, ''))))
print('SI missing schema:', sum(1 for s in slugs if schema(texts.get(s, '')) == 0))
print('SI entries with no description field:', sum(1 for p in si['pages'] if not p.get('description')))

print('\n=== FULL SITE 1171 ===')
print('pages:', len(texts))
allb = [body_text(h) for h in texts.values()]
print('unique bodies:', len(set(allb)))
print('duplicate pages:', sum(1 for b in allb if allb.count(b) > 1))
print('no canonical tag:', sum(1 for h in texts.values() if 'rel="canonical"' not in h.lower()))
print('no meta description:', sum(1 for h in texts.values() if not meta(h)))
print('no H1:', sum(1 for h in texts.values() if not h1(h)))
print('no schema:', sum(1 for h in texts.values() if schema(h) == 0))
print('broken https://https:// in page:', sum(1 for h in texts.values() if 'https://https://' in h))
print('stale 49ac77ed host in page:', sum(1 for h in texts.values() if '49ac77ed' in h))

# write full per-page CSV
rows = []
for p in sorted(texts):
    h = texts[p]
    rows.append({
        'page': p,
        'http': 200,
        'title': title(h) or '',
        'h1': h1(h) or '',
        'meta_len': len(meta(h)),
        'meta_present': bool(meta(h)),
        'schema_blocks': schema(h),
        'canonical': 'rel="canonical"' in h.lower(),
        'in_search_index': p in slugset,
        'duplicate_of_homepage': bool(body_text(h)) and body_text(h) == body_text(texts.get('index.html', '')),
    })
with open('_audit_full_1204.csv', 'w') as f:
    import csv as _csv
    w = _csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print('\nwrote _audit_full_1204.csv rows:', len(rows))

print('\n=== top-level dir listing of html files ===')
print('total html:', len([f for f in os.listdir('.') if f.endswith('.html')]))
print('SI sample 100+ present:', sum(1 for s in slugs if s.startswith('page100')))