import re, urllib.request
from collections import Counter

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124'

def get(path):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, dict(r.headers), r.read().decode('utf-8', 'ignore')
    except Exception as e:
        return None, {}, repr(e)

st, h, body = get('/page04-hvac-filter')
hrefs = re.findall(r'href="(/[^"]*)"', body)
ext = Counter(x.split('?')[0].rsplit('.', 1)[-1] if '.' in x.split('?')[0].split('/')[-1] else 'noext' for x in hrefs)
print('internal link extensions on page04:', ext.most_common(8))
print('sample hrefs:', [x for x in hrefs if not x.startswith('//')][:12])

print('\nsearch.html ld malformed?')
st, h, body = get('/search.html')
print('xrobots:', h.get('x-robots-tag'), 'bytes', len(body))
print('has double-url:', 'https://https://' in body, '| has 49ac77ed:', '49ac77ed' in body)

print('\nhomepage ld urls')
st, h, body = get('/index.html')
print('49ac77ed count:', body.count('49ac77ed'), '| double https count:', body.count('https://https://'))

print('\nrobots.txt / sitemap.xml content')
for p in ['/robots.txt', '/sitemap.xml']:
    st, h, body = get(p)
    print(p, st, h.get('content-type'), 'bytes', len(body), 'is_html', '<!DOCTYPE html>' in body[:200])

print('\n404 test')
st, h, body = get('/this-page-does-not-exist-12345')
print(st, len(body), 'title:', re.search(r'<title>(.*?)</title>', body, re.S).group(1)[:60] if '<title>' in body else None)
