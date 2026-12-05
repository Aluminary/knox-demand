import urllib.request

def fetch(path):
    url = 'https://5cd66aa1.knox-demand.pages.dev/' + path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; seo-audit/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read()
    except Exception as e:
        return None, {'error': repr(e)}, b''

for p in ['page01-afford.html', 'content/page01-afford.html', 'page01.html', 'p01.html', 'about.html', 'glossary.html', 'search.html', 'robots.txt', 'sitemap.xml']:
    st, hd, body = fetch(p)
    print('====', p, st, len(body) if body else 0, '| x-robots:', hd.get('x-robots-tag'))
    if body and st == 200 and len(body) > 100:
        txt = body.decode('utf-8', 'replace')
        import re
        m = re.search(r'<title>(.*?)</title>', txt, re.S)
        print('  title:', (m.group(1).strip()[:100] if m else None))
        h1 = re.findall(r'<h1[^>]*>(.*?)</h1>', txt, re.S | re.I)
        print('  h1:', [re.sub(r'<[^>]+>', '', x).strip()[:100] for x in h1[:2]])
        print('  has noindex meta:', 'noindex' in txt.lower()[:3000])