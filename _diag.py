import urllib.request, json, re, ssl

base = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
ctx = ssl.create_default_context()

def get(path, timeout=30):
    url = base + '/' + path.lstrip('/')
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8', 'Accept-Language': 'en-US,en;q=0.9'})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            body = r.read()
            return r.status, r.geturl(), body
    except Exception as e:
        return 'ERR', str(e), b''

for p in ['index.html', 'sitemap.xml', 'robots.txt', 'search-index.json', 'page01-afford.html']:
    code, final, body = get(p)
    print('='*80)
    print(p, code, 'final=', final, 'len=', len(body))
    print(body[:400].decode('utf-8', 'replace'))