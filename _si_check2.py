import json, glob, os, urllib.request

base = 'https://5cd66aa1.knox-demand.pages.dev'
for u in ['', 'sitemap.xml', 'search-index.json', 'robots.txt']:
    try:
        r = urllib.request.urlopen(base + '/' + u, timeout=30)
        body = r.read(300000)
        print('/', u or 'root', r.status, len(body))
        if u == 'sitemap.xml':
            import re
            locs = re.findall(rb'<loc>(.*?)</loc>', body)
            print('  sitemap locs:', len(locs))
    except Exception as e:
        print('/', u or 'root', 'ERR', e)

d = json.load(open('search-index.json'))
pages = d['pages']
print('search-index entries:', len(pages))
print('first slugs:', [p['slug'] for p in pages[:5]])
html = set(os.path.basename(f) for f in glob.glob('*.html'))
sislugs = set(p['slug'] for p in pages)
print('html files:', len(html))
print('si not on disk:', len(sislugs - html))
print('disk not in si:', len(html - sislugs))
print('sample disk not in si:', sorted(html - sislugs)[:10])
print('sample si not disk:', sorted(sislugs - html)[:10])