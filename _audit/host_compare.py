import re, urllib.request

for host in ['5cd66aa1', 'a2d8cfc8', 'e70725fe']:
    url = f'https://{host}.knox-demand.pages.dev/page01-afford.html'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req, timeout=25).read().decode('utf-8', 'ignore')
        valid = bool(re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'][^"\']+["\']', html, re.I))
        m = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
        print(host, 'bytes', len(html), 'valid_desc', valid, 'title', (m.group(1).strip() if m else None))
    except Exception as e:
        print(host, 'ERR', repr(e))