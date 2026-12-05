import urllib.request, ssl
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()

def get(host, path):
    url = f'https://{host}/{path.lstrip("/")}'
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            body = r.read()
            import re
            t = re.search(rb'<title[^>]*>(.*?)</title>', body, re.S | re.I)
            title = re.sub(rb'\s+', b' ', t.group(1)).decode('utf-8', 'replace').strip() if t else ''
            return r.status, r.headers.get('content-type'), len(body), title[:100]
    except Exception as e:
        return 'ERR', str(e), 0, ''

for host in ['5cd66aa1.knox-demand.pages.dev', '5c8052c7.knox-demand.pages.dev']:
    print('='*70)
    print(host)
    for p in ['', 'page22-home-repair-basics.html', 'page23-home-repair-tools.html', 'search.html', 'sitemap.xml']:
        print(' ', p or '/', get(host, p))