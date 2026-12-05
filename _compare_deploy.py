import urllib.request, re, hashlib

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path, accept='text/html,application/xhtml+xml'):
    req = urllib.request.Request(BASE + path, headers={'User-Agent': UA, 'Accept': accept})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.status, r.headers.get('Content-Type'), r.read()

def fields(h):
    t = re.search(r'<title[^>]*>(.*?)</title>', h, re.S | re.I)
    title = re.sub(r'\s+', ' ', t.group(1)).strip() if t else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I)
    meta = ''
    if m:
        mm = re.search(r'content=["\'](.*?)["\']', m.group(0), re.S | re.I)
        meta = re.sub(r'\s+', ' ', mm.group(1)).strip() if mm else ''
    h1 = ''
    m = re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S | re.I)
    if m:
        h1 = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m.group(1))).strip()
    return title, meta, h1

print('--- non-HTML paths ---')
for p in ['/style.css', '/search-index.json', '/robots.txt', '/sitemap.xml', '/favicon.ico', '/nonexistent/deep/path']:
    try:
        st, ct, body = get(p)
        print(f'{p:35} {st} {ct} len={len(body)} md5={hashlib.md5(body).hexdigest()[:10]}')
    except Exception as e:
        print(p, 'ERR', e)

print('\n--- local vs live sample ---')
samples = [
    ('page01-afford.html', True), ('page04-hvac-filter.html', True),
    ('page23-basics-home-repair-basics.html', True), ('page50-hvac-air-filter-replacement.html', True),
    ('page100_exterior-exterior-repair-cost.html', False), ('page200_deck-deck-repair.html', False),
    ('page300_flooring-flooring-repairs.html', False), ('page400_basement-basement-repairs.html', False),
    ('page500-story-home-journey.html.html', False),
]
for f, indexed in samples:
    stem = f[:-5]
    try:
        local = open(f, encoding='utf-8', errors='replace').read()
    except Exception as e:
        print(f, 'LOCAL MISSING', e)
        continue
    lt, lm, lh = fields(local)
    try:
        st, ct, body = get('/' + stem)
        lt2, lm2, lh2 = fields(body.decode('utf-8', errors='replace'))
    except Exception as e:
        lt2 = lm2 = lh2 = f'ERR {e}'
    print(f'\n{f} (indexed={indexed})')
    print('  LOCAL :', lt[:80], '| meta', len(lm), '| H1', lh[:60])
    print('  LIVE  :', str(lt2)[:80], '| meta', len(lm2) if isinstance(lm2, str) else lm2, '| H1', str(lh2)[:60])