import re, urllib.request

BASE = 'https://e70725fe.knox-demand.pages.dev'
for slug in ['page18-winterize.html', 'search.html', 'index.html']:
    url = BASE + '/' + slug
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
        t = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
        print(slug, '200 bytes', len(html), 'title', t.group(1).strip() if t else None)
    except Exception as e:
        print(slug, 'ERR', repr(e))