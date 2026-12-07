import json, re, collections, urllib.request

BASE = 'https://5cd66aa1.knox-demand.pages.dev'

def get(slug):
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode('utf-8', 'ignore')

for slug in ['page01-afford.html', 'page99_repair-service-repair-services.html', 'index.html']:
    html = get(slug)
    blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S|re.I)
    print('='*20, slug, 'blocks:', len(blocks))
    for b in blocks:
        try:
            o = json.loads(b.strip())
            print(json.dumps(o, indent=1)[:2500])
        except Exception as e:
            print('INVALID', e, b[:200])
    print()