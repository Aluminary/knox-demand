import csv, collections, glob, os, re
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_title = False; self.title = ''
        self.in_h1 = False; self.h1 = []
        self.meta_desc = ''
    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'title': self.in_title = True
        elif tag == 'h1': self.in_h1 = True; self.h1 = []
        elif tag == 'meta' and a.get('name', '').lower() == 'description': self.meta_desc = a.get('content', '')
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        elif tag == 'h1': self.in_h1 = False
    def handle_data(self, data):
        if self.in_title: self.title += data
        if self.in_h1: self.h1.append(data)

rows = list(csv.DictReader(open('_audit_work/live_crawl.csv', encoding='utf-8')))
titles = collections.defaultdict(list)
for r in rows:
    titles[r['title']].append(r['slug'])
dups = {t: s for t, s in titles.items() if len(s) > 1}
print('duplicate title groups:', len(dups), 'pages involved:', sum(len(v) for v in dups.values()))
for t, slugs in sorted(dups.items(), key=lambda x: -len(x[1]))[:15]:
    print(f'\n{len(slugs)} | {t[:100]}')
    print('  ', slugs[:8])

# local duplicates
local_titles = collections.defaultdict(list)
for path in glob.glob('content/*.html'):
    html = open(path, encoding='utf-8', errors='ignore').read()
    p = P(); p.feed(html)
    local_titles[' '.join(p.title.split())].append(os.path.basename(path))
ldups = {t: s for t, s in local_titles.items() if len(s) > 1}
print('\nLOCAL duplicate title groups:', len(ldups), 'pages involved:', sum(len(v) for v in ldups.values()))
for t, slugs in sorted(ldups.items(), key=lambda x: -len(x[1]))[:10]:
    print(f'  {len(slugs)} | {t[:90]}')
