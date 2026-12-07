import re, os, html

def parse(path):
    h = open(path, encoding='utf-8', errors='ignore').read()
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S|re.I)
    title = re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t.group(1)))).strip() if t else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I)
    desc=''
    if m:
        cm=re.search(r'content=["\'](.*?)["\']', m.group(0), re.S|re.I)
        if cm: desc=re.sub(r'\s+',' ',html.unescape(cm.group(1))).strip()
    return len(title), len(desc)

sm = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
slugs = []
for u in urls:
    p = u.split('knox-demand.pages.dev')[-1].split('?')[0]
    if p in ('', '/'):
        p = 'index.html'
    slugs.append(p.lstrip('/'))

tl = []
dl = []
for s in slugs:
    p = 'content/' + s
    if os.path.exists(p):
        a, b = parse(p)
        tl.append(a); dl.append(b)
print('pages:', len(tl))
print('title <50:', sum(1 for x in tl if x < 50), '50-60:', sum(1 for x in tl if 50 <= x <= 60), '>60:', sum(1 for x in tl if x > 60))
print('meta <150:', sum(1 for x in dl if x < 150), '150-160:', sum(1 for x in dl if 150 <= x <= 160), '>160:', sum(1 for x in dl if x > 160))
print('title 0:', sum(1 for x in tl if x == 0), 'meta 0:', sum(1 for x in dl if x == 0))
