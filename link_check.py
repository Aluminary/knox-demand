import urllib.request, re
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
pages = ['/', '/page01-afford', '/page04-hvac-filter', '/page100_appliances-appliance-repairs-near-me', '/page200_doors-door-home-repair', '/search.html']

def get(path):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return path, r.status, r.read().decode('utf-8', 'ignore')
    except Exception as e:
        return path, 0, repr(e)

def internal_links(html):
    links = re.findall(r'href=["\']([^"\']+)["\']', html, flags=re.I)
    internal = []
    for l in links:
        if l.startswith('#') or l.startswith('mailto:') or l.startswith('tel:') or l.startswith('http'):
            continue
        internal.append(l)
    return links, internal

with ThreadPoolExecutor(max_workers=6) as ex:
    for path, status, html in ex.map(get, pages):
        links, internal = internal_links(html)
        print('=' * 70)
        print(path, 'HTTP', status, 'bytes', len(html))
        print('total hrefs:', len(links), 'internal-ish:', len(internal))
        for l in internal[:25]:
            print('  ', l[:160])
        # detect homepage soft-404
        if 'Every Homeowner Question,Answered' in html and '<title>Knox Demand | Every Homeowner Question, Answered</title>' in html:
            print('  !! HOMEPAGE CONTENT (soft 404)' if path != '/' else '  (homepage itself)')
