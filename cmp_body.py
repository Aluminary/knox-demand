import urllib.request, urllib.error, hashlib

BASE = 'https://5cd66aa1.knox-demand.pages.dev'

def get(path):
    req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read()
            return r.status, r.headers.get('Content-Type',''), hashlib.sha1(body).hexdigest()[:10], len(body)
    except urllib.error.HTTPError as e:
        body = e.read()
        return e.code, '', hashlib.sha1(body).hexdigest()[:10], len(body)

for p in ['index', 'about', 'glossary', 'search', 'page08-electrical']:
    st, ct, dig, ln = get(p)
    print(f"{p:25} HTTP {st} | CT={ct} | len={ln} | sha={dig}")
