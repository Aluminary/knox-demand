import json, re, urllib.request

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
for slug in ['page06-electrical.html', 'page19-bed-bug-bites.html', 'page20-toddler-bed.html']:
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
    print('='*30, slug, 'blocks:', len(blocks))
    for b in blocks:
        try:
            print(json.dumps(json.loads(b.strip()), indent=1)[:2000])
        except Exception as e:
            print('INVALID JSON:', e)
    print()