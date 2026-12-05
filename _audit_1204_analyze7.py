import json, re, os, hashlib, pickle, urllib.request
from collections import Counter

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
CACHE = '_pages_1204.pkl'
disk = sorted(f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('_') and 'tmp' not in f.lower())

def get(path, timeout=20):
    try:
        req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.read().decode('utf-8', 'replace')
    except Exception as e:
        return ''

if os.path.exists(CACHE):
    texts = pickle.load(open(CACHE, 'rb'))
else:
    texts = {}
    for i, p in enumerate(disk):
        texts[p] = get(p)
        if (i + 1) % 100 == 0:
            print('  cached %d/%d' % (i + 1, len(disk)), flush=True)
    pickle.dump(texts, open(CACHE, 'wb'))

def body_text(h):
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
    h = re.sub(r'(?s)<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', h).strip()

def title(h):
    m = re.search(r'<title>(.*?)</title>', h, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else None

print('\n=== UNIQUE CONTENT ===')
hashes = Counter(hashlib.sha1(body_text(h).encode()).hexdigest() for h in texts.values())
print('pages:', len(texts))
print('unique body hashes:', len(hashes))
print('pages in duplicate groups:', sum(n for n in hashes.values() if n > 1))
print('\nlargest duplicate groups:')
for hh, n in hashes.most_common(6):
    if n > 1:
        ex = [p for p, h in texts.items() if hashlib.sha1(body_text(h).encode()).hexdigest() == hh][:3]
        print('  x%-4d e.g. %s' % (n, ex))

print('\n=== identical to index.html ===')
home = body_text(texts.get('index.html', ''))
same = [p for p, h in texts.items() if body_text(h) == home and p != 'index.html']
print('count:', len(same), 'sample:', same[:12])

print('\n=== title distribution ===')
tc = Counter(title(h) for h in texts.values())
print('distinct titles:', len(tc))
for t, n in tc.most_common(10):
    print('  x%-4d %s' % (n, (t or 'NONE')[:70]))

print('\n=== title lengths ===')
tl = [len(title(h) or '') for h in texts.values()]
print('min %d max %d avg %.0f' % (min(tl), max(tl), sum(tl)/len(tl)))
print('<50:', sum(1 for n in tl if n < 50), 'of', len(tl))

print('\n=== page100 vs index.html ===')
print('page100 == index:', texts.get('page100_exterior-exterior-repair-cost.html') == texts.get('index.html'))
print('page100 body == index body:', body_text(texts.get('page100_exterior-exterior-repair-cost.html', '')) == home)