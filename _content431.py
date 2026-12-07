import re, os, html, json

def parse(path):
    h = open(path, encoding='utf-8', errors='ignore').read()
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S|re.I)
    title = re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t.group(1)))).strip() if t else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I)
    desc=''
    if m:
        cm=re.search(r'content=["\'](.*?)["\']', m.group(0), re.S|re.I)
        if cm: desc=re.sub(r'\s+',' ',html.unescape(cm.group(1))).strip()
    h1 = len(re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S|re.I))
    can = bool(re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', h, re.I))
    ld = len(re.findall(r'application/ld\+json', h, re.I))
    return title, desc, h1, can, ld

sm = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
slugs = []
for u in urls:
    p = u.split('knox-demand.pages.dev')[-1].split('?')[0]
    if p in ('', '/'):
        p = 'index.html'
    slugs.append(p.lstrip('/'))

print('sitemap slugs:', len(slugs))
rows = []
for s in slugs:
    p = 'content/' + s
    if not os.path.exists(p):
        rows.append((s, None)); continue
    rows.append((s, parse(p)))
ok = [r for r in rows if r[1]]
print('found:', len(ok), 'missing:', [r[0] for r in rows if not r[1]])
print('title 50-60:', sum(1 for _,x in ok if 50 <= len(x[0]) <= 60))
print('title <50:', sum(1 for _,x in ok if len(x[0]) < 50))
print('meta 150-160:', sum(1 for _,x in ok if 150 <= len(x[1]) <= 160))
print('meta <150:', sum(1 for _,x in ok if len(x[1]) < 150))
print('h1==1:', sum(1 for _,x in ok if x[2] == 1))
print('canonical:', sum(1 for _,x in ok if x[3]))
print('schema blocks:', sum(1 for _,x in ok if x[4] > 0))
print('all basic (title+meta+h1+canon+schema):', sum(1 for _,x in ok if 50 <= len(x[0]) <= 60 and 150 <= len(x[1]) <= 160 and x[2] == 1 and x[3] and x[4] > 0))
