import re, os, hashlib, collections

sm = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
urls = re.findall(r'<loc>([^<]+)</loc>', sm)
slugs = []
for u in urls:
    p = u.split('knox-demand.pages.dev')[-1].split('?')[0]
    if p in ('', '/'):
        p = 'index.html'
    slugs.append(p.lstrip('/'))

hashes = {}
for s in slugs:
    p = 'content/' + s
    if os.path.exists(p):
        hashes[s] = hashlib.sha256(open(p, 'rb').read()).hexdigest()

by = collections.defaultdict(list)
for s, h in hashes.items():
    by[h].append(s)
dups = {h: v for h, v in by.items() if len(v) > 1}
print('431 pages:', len(hashes))
print('duplicate groups:', len(dups), 'pages in groups:', sum(len(v) for v in dups.values()))
for h, v in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:15]:
    print(len(v), v[:6])
