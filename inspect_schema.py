import urllib.request, re, json

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
for path in ['/', '/search.html']:
    req = urllib.request.Request(BASE + path, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=20) as r:
        html = r.read().decode('utf-8', 'ignore')
    print('=' * 70)
    print(path, 'bytes', len(html))
    print('H1 count:', len(re.findall(r'<h1', html, flags=re.I)))
    m = re.search(r'<h1[^>]*>(.*?)</h1>', html, flags=re.S|re.I)
    print('H1:', re.sub(r'<[^>]+>', '', m.group(1)).strip()[:200] if m else None)
    for i, block in enumerate(re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, flags=re.S|re.I)):
        print(f'--- JSON-LD {i} ---')
        print(block.strip()[:2000])
