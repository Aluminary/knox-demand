import re, urllib.request, collections, json

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
req = urllib.request.Request(BASE + '/', headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
print('html bytes:', len(html))
hrefs = re.findall(r'href=["\']([^"\']+)["\']', html, re.I)
print('total hrefs:', len(hrefs))
print('sample:', hrefs[:30])
internal = [h for h in hrefs if 'knox-demand.pages.dev' in h or h.startswith('/') or h.endswith('.html')]
print('internal-ish:', len(internal))
print('unique internal-ish:', len(set(internal)))
print('first 40 unique:', list(dict.fromkeys(internal))[:40])
# count links per page for a few known pages
for slug in ['page01-afford.html', 'page06-electrical.html']:
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0'})
    h = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    hs = re.findall(r'href=["\']([^"\']+)["\']', h, re.I)
    print(slug, 'hrefs:', len(hs), 'internal:', len([x for x in hs if 'knox-demand.pages.dev' in x or x.startswith('/')]))
    print('  sample:', hs[:15])