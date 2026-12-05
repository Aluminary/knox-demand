import urllib.request, ssl, hashlib, os, re, json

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

for p in ['index.html', 'page01-afford.html', 'page03-leaky-faucet.html', 'search-index.json', 'sitemap.xml', 'robots.txt']:
    code, body = get(p)
    print('='*70)
    print(p, code, len(body))
    local = p
    if os.path.exists(local):
        lb = open(local, 'rb').read()
        print(' local len', len(lb), 'sha', hashlib.sha256(lb).hexdigest()[:12], 'live sha', hashlib.sha256(body).hexdigest()[:12], 'same', lb == body)
    if p.endswith('.html') and len(body) < 20000:
        txt = body.decode('utf-8', 'replace')
        t = re.search(r'<title>(.*?)</title>', txt, re.S)
        print(' title:', t.group(1)[:120] if t else None)
        print(' h1:', re.findall(r'<h1[^>]*>(.*?)</h1>', txt, re.S)[:2])
        print(' schema:', txt.count('application/ld+json'))
        print(' meta desc:', re.search(r'<meta name="description" content="([^"]{0,80})', txt).group(1)[:80] if re.search(r'<meta name="description" content="([^"]{0,80})', txt) else None)