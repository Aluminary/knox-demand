import csv, json, os, re, glob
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
        elif tag == 'h1': self.in_h1 = True; self.h1 = []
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

def parse_local(path):
    html = open(path, encoding='utf-8', errors='ignore').read()
    p = P(); p.feed(html)
    types = []
    for b in p.ld:
        try:
            o = json.loads(b)
            for it in (o if isinstance(o, list) else [o]):
                if isinstance(it, dict) and it.get('@type'): types.append(it['@type'])
        except Exception: pass
    return {'slug': os.path.basename(path), 'title': ' '.join(p.title.split()),
            'meta': ' '.join(p.meta_desc.split()), 'h1': ' '.join(''.join(p.h1).split()),
            'ld_types': types}

live = {r['slug']: r for r in csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8'))}
local = {}
for path in glob.glob('content/*.html'):
    d = parse_local(path)
    local[d['slug']] = d

missing_meta_live = [r['slug'] for r in live.values() if not r['meta']]
print('live missing meta:', len(missing_meta_live))
print('\nlocal meta for those slugs:')
for s in missing_meta_live:
    l = local.get(s)
    print(s, '| local meta:', 'YES' if l and l['meta'] else 'NO', '| local h1:', (l['h1'][:60] if l else 'N/A'))

print('\n=== pages where local has meta but live does not ===')
fixed = [s for s in missing_meta_live if local.get(s) and local[s]['meta']]
print(len(fixed), fixed)

print('\n=== live ld bad url vs local ===')
bad = [r['slug'] for r in live.values() if r['ld_bad_url'] not in ('0', '0.0', '')]
print('live bad url count:', len(bad))
# check local bad url count
def local_bad(slug):
    html = open('content/' + slug, encoding='utf-8', errors='ignore').read()
    n = 0
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            o = json.loads(b)
        except Exception:
            continue
        if 'https://https://' in json.dumps(o, ensure_ascii=False) or '.pages.dev.knox-demand' in json.dumps(o, ensure_ascii=False):
            n += 1
    return n
loc_bad = [s for s in local if local_bad(s)]
print('local bad url count:', len(loc_bad), loc_bad[:30])

print('\n=== local pages not in live crawl ===')
print(sorted(set(local) - set(live)))
print('\n=== live crawl slugs not in local ===')
print(sorted(set(live) - set(local)))
