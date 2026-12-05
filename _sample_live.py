import json, urllib.request, ssl, re, hashlib, random

base = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
ctx = ssl.create_default_context()

def get(path, timeout=30):
    req = urllib.request.Request(base + '/' + path.lstrip('/'), headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            return r.status, r.read()
    except Exception as e:
        return 'ERR', str(e).encode()

pages = json.load(open('search-index.json'))['pages']
print('total', len(pages))
random.seed(3)
sample = random.sample(pages, 12)
for p in sample:
    code, body = get(p['slug'])
    txt = body.decode('utf-8', 'replace')
    t = re.search(r'<title>(.*?)</title>', txt, re.S)
    print('='*80)
    print(p['slug'], '| si title:', p['title'][:70])
    print(' http', code, 'len', len(body), 'sha', hashlib.sha256(body).hexdigest()[:8])
    print(' live title:', (t.group(1)[:120] if t else None))