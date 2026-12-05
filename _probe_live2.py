import urllib.request

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; seo-audit/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
            return r.status, dict(r.headers), data
    except Exception as e:
        return None, {'error': repr(e)}, b''

for url in ['https://5cd66aa1.knox-demand.pages.dev/',
            'https://e70725fe.knox-demand.pages.dev/',
            'https://a2d8cfc8.knox-demand.pages.dev/']:
    st, hd, body = fetch(url)
    print('====', url, st, len(body) if body else 0)
    if body:
        print(body[:2000].decode('utf-8', 'replace'))
    print('x-robots:', hd.get('x-robots-tag'), '| ctype:', hd.get('content-type'))