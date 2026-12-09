import os, re, json, sys

root = 'content'
files = ['page500-story-home-journey.html', 'page160_footwear-footwear-repair-services.html']

def words(h):
    h = re.sub(r'<script.*?</script>', ' ', h, flags=re.S | re.I)
    h = re.sub(r'<style.*?</style>', ' ', h, flags=re.S | re.I)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z'’\-]*", re.sub(r'<[^>]+>', ' ', h)))

def links(h):
    return re.findall(r'href="([^"]+)"', h)

def imgs(h):
    return re.findall(r'<img[^>]+>', h)

for f in files:
    p = os.path.join(root, f)
    h = open(p, encoding='utf-8').read()
    print('==', f)
    print('words', words(h))
    print('h2', len(re.findall(r'<h2', h, re.I)))
    print('h1', len(re.findall(r'<h1', h, re.I)))
    print('img count', len(imgs(h)), 'alt', len(re.findall(r'alt="[^"]+"', h)))
    t = re.search(r'<title>(.*?)</title>', h, re.S | re.I).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    print('title', len(t), '|', t)
    print('desc', len(d))
    print('em dash', '—' in h)
    bad = [w for w in ['leverage', 'robust', 'seamless', 'utilize', 'delve', 'moreover', 'furthermore'] if w in h.lower()]
    print('ai words', bad)
    print('jsonld blocks', h.count('application/ld+json'))
    # internal links
    base = os.path.dirname(p)
    broken = []
    for l in links(h):
        if l.startswith(('http://', 'https://', 'mailto:', 'tel:', '#')) or l.startswith('data:'):
            continue
        target = l.split('#')[0]
        if not target:
            continue
        if not os.path.exists(os.path.join(base, target)):
            broken.append(l)
    print('broken internal', broken)
    # images
    for img in re.findall(r'<img[^>]+src="([^"]+)"', h):
        if not os.path.exists(os.path.join(base, img)):
            print('BROKEN IMG', img)
    # self link check in related
    print('self link in related', f in h)
    print('cta', 'class="cta"' in h, 'callout', 'class="callout"' in h, 'related', 'class="related"' in h)