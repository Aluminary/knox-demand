import json, re, os, hashlib, urllib.request
from collections import Counter

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
disk = sorted(f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('_') and 'tmp' not in f.lower())

def get(path, timeout=20):
    try:
        req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': 'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.read().decode('utf-8', 'replace')
    except Exception:
        return None

def body_text(h):
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
    h = re.sub(r'(?s)<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', h).strip()

def title(h):
    m = re.search(r'<title>(.*?)</title>', h, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else None

print('crawling %d pages...' % len(disk))
texts = {}
for p in disk:
    h = get(p)
    texts[p] = body_text(h) if h else ''

print('\n=== UNIQUE CONTENT ===')
hashes = Counter(hashlib.sha1(t.encode()).hexdigest() for t in texts.values())
print('pages:', len(texts))
print('unique body hashes:', len(hashes))
print('duplicate groups (pages sharing body):', sum(1 for h, n in hashes.items() if n > 1))
print('pages in duplicate groups:', sum(n for h, n in hashes.items() if n > 1))
print('\nlargest duplicate groups:')
for h, n in hashes.most_common(8):
    if n > 1:
        ex = [p for p, t in texts.items() if hashlib.sha1(t.encode()).hexdigest() == h][:4]
        print('  x%-4d e.g. %s' % (n, ex))

print('\n=== pages identical to index.html ===')
home = texts.get('index.html', '')
same = [p for p, t in texts.items() if t and t == home]
print('identical to homepage:', len(same))
print('  sample:', same[:15])

print('\n=== title distribution (real pages) ===')
tc = Counter()
for p in disk:
    h = get(p)
    tc[title(h) if h else None] += 1
print('distinct titles:', len(tc))
for t, n in tc.most_common(12):
    print('  x%-4d %s' % (n, (t or 'NONE')[:70]))

print('\n=== length checks across all real pages ===')
tl = [len(title(get(p)) or '') for p in disk]
print('title len min %d max %d avg %.0f' % (min(tl), max(tl), sum(tl)/len(tl)))
print('titles <50:', sum(1 for n in tl if n < 50), 'of', len(tl))

print('\n=== does index.html match page100 exactly? ===')
h100 = get('page100_exterior-exterior-repair-cost.html')
print('page100 len:', len(h100 or ''), 'index len:', len(get('index.html') or ''))
print('page100 == index.html:', (h100 or '') == (get('index.html') or ''))