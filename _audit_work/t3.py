import json, csv, urllib.request, re
from html.parser import HTMLParser

BASE = 'https://5cd66aa1.knox-demand.pages.dev'

def get(path, ua='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': ua})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, dict(r.headers), r.read().decode('utf-8', 'ignore')
    except Exception as e:
        return None, {}, repr(e)

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ''; self.in_t = False; self.h1 = []; self._h = []
    def handle_starttag(self, tag, attrs):
        if tag == 'title': self.in_t = True
        elif tag == 'h1': self._h = []
    def handle_endtag(self, tag):
        if tag == 'title': self.in_t = False
        elif tag == 'h1': self.h1.append(' '.join(''.join(self._h).split()))
    def handle_data(self, d):
        if self.in_t: self.title += d
        if self._h is not None and self.h1: self._h.append(d)

rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
print('rows:', len(rows))
nonidx = [r for r in rows if r['in_local_index'] == 'no']
print('not indexed:', len(nonidx))
print('sample non-indexed:', [r['slug'] for r in nonidx[:12]])

# examine a few non-indexed pages
for r in nonidx[:6] + [r for r in rows if r['in_local_index'] == 'yes'][:3]:
    slug = r['slug']
    st, h, body = get('/' + slug)
    p = P(); p.feed(body)
    print('-' * 70)
    print(slug, '->', st, 'ctype', h.get('Content-Type'), 'xrobots', h.get('X-Robots-Tag'))
    print('  body_title:', ' '.join(p.title.split())[:90])
    print('  body_h1:', p.h1[:1])
    print('  csv_h1:', r['h1'][:90])
    print('  same_as_csv_title:', ' '.join(p.title.split()) == r['title'])
