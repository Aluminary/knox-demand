import os, re, json, glob, collections
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False; self.title = ''
        self.in_h1 = False; self.h1 = []; self.h1_count = 0
        self.meta_desc = ''
        self.ld = []; self._ld = None
        self.canonical = None
    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'title': self.in_title = True
        elif tag == 'h1': self.in_h1 = True; self.h1 = []; self.h1_count += 1
        elif tag == 'meta' and a.get('name', '').lower() == 'description': self.meta_desc = a.get('content', '')
        elif tag == 'link' and a.get('rel', '').lower() == 'canonical': self.canonical = a.get('href', '')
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

def parse(path):
    html = open(path, encoding='utf-8', errors='ignore').read()
    p = P(); p.feed(html)
    types = []; bad = 0; badurl = 0
    for b in p.ld:
        try:
            o = json.loads(b)
        except Exception:
            bad += 1; continue
        for it in (o if isinstance(o, list) else [o]):
            if isinstance(it, dict) and it.get('@type'):
                t = it['@type']
                types.extend(t if isinstance(t, list) else [t])
        blob = json.dumps(o, ensure_ascii=False)
        if 'https://https://' in blob or '.pages.dev.knox-demand' in blob:
            badurl += 1
    return {'slug': os.path.basename(path), 'title': ' '.join(p.title.split()),
            'meta': ' '.join(p.meta_desc.split()), 'h1': ' '.join(''.join(p.h1).split()),
            'h1_count': p.h1_count, 'ld_types': types, 'ld_bad': bad, 'ld_badurl': badurl,
            'canonical': p.canonical or ''}

rows = [parse(p) for p in sorted(glob.glob('content/*.html'))]
print('local pages:', len(rows))
print('missing meta:', sum(1 for r in rows if not r['meta']))
print('missing h1:', sum(1 for r in rows if r['h1_count'] == 0))
print('multi h1:', sum(1 for r in rows if r['h1_count'] > 1))
print('no canonical:', sum(1 for r in rows if not r['canonical']))
print('no ld:', sum(1 for r in rows if not r['ld_types']))
print('ld invalid:', sum(1 for r in rows if r['ld_bad']))
print('ld badurl:', sum(1 for r in rows if r['ld_badurl']))
print('ld types:', collections.Counter(t for r in rows for t in r['ld_types']).most_common(10))
print('\nduplicate title groups:')
d = collections.defaultdict(list)
for r in rows: d[r['title']].append(r['slug'])
dups = {t: s for t, s in d.items() if len(s) > 1}
print('groups:', len(dups), 'pages:', sum(len(v) for v in dups.values()))
for t, s in sorted(dups.items(), key=lambda x: -len(x[1])):
    print(' ', len(s), '|', t[:90], '|', s[:4])
print('\nsample local H1s:')
for s in ['page06-electrical.html', 'page09-hvac-system.html', 'page11-lawn.html', 'page100_home-repair-home-repairs.html']:
    r = next((x for x in rows if x['slug'] == s), None)
    if r: print(' ', s, '|', r['h1'][:80], '| title:', r['title'][:70], '| canon:', bool(r['canonical']))
