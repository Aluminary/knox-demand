import json, urllib.request
from html.parser import HTMLParser

BASE = 'https://5cd66aa1.knox-demand.pages.dev'

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title = ''
        self.in_h1 = False
        self.h1 = []
        self.meta = {}
        self.ld = []
        self._ld = None
    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'title': self.in_title = True
        elif tag == 'h1': self.in_h1 = True
        elif tag == 'meta':
            n = a.get('name', '').lower()
            if n == 'description': self.meta['desc'] = a.get('content', '')
        elif tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
            self._ld = []
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        elif tag == 'h1': self.in_h1 = False
        elif tag == 'script' and self._ld is not None:
            self.ld.append(''.join(self._ld)); self._ld = None
    def handle_data(self, d):
        if self.in_title: self.title += d
        if self.in_h1: self.h1.append(d)
        if self._ld is not None: self._ld.append(d)

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; SEOCheck/1.0)'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.geturl(), r.read().decode('utf-8', 'ignore')

print('=== live search-index ===')
try:
    st, fin, body = get(BASE + '/search-index.json')
    d = json.loads(body)
    print('status', st, 'pages', len(d.get('pages', [])), 'first', d.get('pages', [{}])[0].get('slug'))
except Exception as e:
    print('search-index fetch error:', e)

print('\n=== live page01 ===')
st, fin, html = get(BASE + '/page01-afford')
p = P(); p.feed(html)
print('status', st, 'final', fin)
print('title:', p.title)
print('meta:', p.meta.get('desc', '')[:200])
print('h1:', ' '.join(''.join(p.h1).split()))
print('ld blocks:', len(p.ld))
for i, b in enumerate(p.ld):
    try:
        o = json.loads(b)
        print(i, 'valid', o.get('@type'), '| headline:', str(o.get('headline'))[:80], '| url:', o.get('url'))
    except Exception as e:
        print(i, 'INVALID', e, b[:200])
