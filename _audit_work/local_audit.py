import os, re, json, glob
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False; self.title = ''
        self.in_h1 = False; self.h1 = []
        self.meta_desc = ''
        self.ld = []; self._ld = None
    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'title': self.in_title = True
        elif tag == 'h1': self.in_h1 = True
        elif tag == 'meta' and a.get('name', '').lower() == 'description': self.meta_desc = a.get('content', '')
        elif tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json': self._ld = []
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        elif tag == 'h1': self.in_h1 = False
        elif tag == 'script' and self._ld is not None:
            self.ld.append(''.join(self._ld)); self._ld = None
    def handle_data(self, data):
        if self.in_title: self.title += data
        if self.in_h1: self.h1.append(data)
        if self._ld is not None: self._ld.append(data)

def parse(html):
    p = P(); p.feed(html)
    types = []
    for b in p.ld:
        try:
            o = json.loads(b)
            items = o if isinstance(o, list) else [o]
            for it in items:
                if isinstance(it, dict) and it.get('@type'): types.append(it['@type'])
        except Exception: pass
    return {
        'title': ' '.join(p.title.split()),
        'meta': ' '.join(p.meta_desc.split()),
        'h1': ' '.join(''.join(p.h1).split()),
        'ld_types': types,
        'ld_blocks': len(p.ld),
    }

rows = []
for path in sorted(glob.glob('content/*.html')):
    slug = os.path.basename(path)
    html = open(path, encoding='utf-8', errors='ignore').read()
    d = parse(html)
    d['slug'] = slug
    rows.append(d)

print('local pages:', len(rows))
print('local missing meta:', sum(1 for r in rows if not r['meta']))
print('local missing h1:', sum(1 for r in rows if not r['h1']))
print('local no ld:', sum(1 for r in rows if not r['ld_blocks']))
print('local ld blocks dist:', {n: sum(1 for r in rows if r['ld_blocks'] == n) for n in sorted(set(r['ld_blocks'] for r in rows))})
from collections import Counter
c = Counter(t for r in rows for t in r['ld_types'])
print('local ld types:', c.most_common(20))
print('\nlocal missing meta rows:')
for r in rows:
    if not r['meta']:
        print(r['slug'], '|', r['title'][:70], '| ld:', r['ld_types'])
