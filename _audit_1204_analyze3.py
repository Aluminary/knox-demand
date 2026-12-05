import json, re, os, urllib.request
from html.parser import HTMLParser
from collections import Counter, defaultdict

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
d = json.load(open('_audit_live_1204.json'))


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.title = []
        self.meta = {}
        self.links = []
        self.h1 = []
        self._in_h1 = False
        self._cur_h1 = []
        self.schemas = []
        self._in_sc = False
        self._sc_buf = []
        self._sc_type = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title':
            self.in_title = True
        elif tag == 'meta':
            self.meta[(a.get('name') or a.get('property') or '').lower()] = a.get('content')
        elif tag == 'link':
            self.links.append(a)
        elif tag == 'h1':
            self._in_h1 = True
            self._cur_h1 = []
        elif tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
            self._in_sc = True
            self._sc_buf = []

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        elif tag == 'h1':
            self._in_h1 = False
            self.h1.append(''.join(self._cur_h1))
        elif tag == 'script' and self._in_sc:
            self._in_sc = False
            self.schemas.append(''.join(self._sc_buf))

    def handle_data(self, data):
        if self.in_title:
            self.title.append(data)
        if self._in_h1:
            self._cur_h1.append(data)
        if self._in_sc:
            self._sc_buf.append(data)


def parse(html):
    p = P()
    p.feed(html)
    return p


def get(path):
    req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')


print('=== ROBUST META / CANONICAL / JSON-LD URL CHECK ===')
missing_meta = []
no_canonical = []
broken_jsonld_urls = []
meta_lens = []
canon_lens = []
bad_schema_url_pages = []

for x in d:
    path = x['page']
    try:
        html = get(path)
    except Exception as e:
        print('FETCH FAIL', path, e)
        continue
    p = parse(html)
    desc = p.meta.get('description')
    meta_lens.append(len(desc or ''))
    if not desc:
        missing_meta.append(path)
    # canonical
    canon = [l.get('href') for l in p.links if (l.get('rel') or '').lower() == 'canonical']
    if not canon:
        no_canonical.append(path)
    else:
        canon_lens.append(len(canon[0]))
        if 'https://https://' in canon[0] or '49ac77ed' in canon[0]:
            broken_jsonld_urls.append((path, canon[0]))
    # jsonld URLs
    for s in p.schemas:
        if 'https://https://' in s or '49ac77ed' in s:
            bad_schema_url_pages.append(path)
            break

print('\npages:', len(d))
print('NO meta description:', len(missing_meta), missing_meta[:20])
print('meta len: min %d max %d avg %.0f' % (min(meta_lens), max(meta_lens), sum(meta_lens)/len(meta_lens)))
print('meta <150:', sum(1 for n in meta_lens if n < 150), ' 150-160:', sum(1 for n in meta_lens if 150 <= n <= 160), ' >160:', sum(1 for n in meta_lens if n > 160))
print('\nNO canonical tag:', len(no_canonical))
print('pages with broken/absurd canonical+jsonld URLs:', len(set(broken_jsonld_urls) | set(bad_schema_url_pages)))
print('sample broken canonical:', [c for c in broken_jsonld_urls][:3])
print('sample jsonld broken pages:', bad_schema_url_pages[:5])

print('\n=== SITEMAP / ROBOTS ===')
for p in ['sitemap.xml', 'robots.txt']:
    req = urllib.request.Request(BASE + '/' + p, headers={'User-Agent': 'Mozilla/5.0'})
    r = urllib.request.urlopen(req, timeout=30)
    ct = r.headers.get('Content-Type')
    b = r.read().decode('utf-8', 'replace')
    print('%s -> HTTP %s CT=%s len=%d' % (p, r.status, ct, len(b)))
    print('   is HTML:', '<html' in b[:2000].lower())
    print('   head:', b[:220].replace('\n', ' '))

print('\n=== page08-electrical.html ===')
h = get('page08-electrical.html')
print('title:', re.search(r'<title>(.*?)</title>', h, re.S).group(1).strip()[:120])
print('h1:', re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S).group(1).strip()[:120])
print('body len:', len(re.sub(r'<[^>]+>', ' ', h)))
print('contains "tripped breaker":', 'tripped breaker' in h.lower())
print('contains "every homeowner question":', 'every homeowner question' in h.lower())