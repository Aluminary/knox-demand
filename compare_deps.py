import json, urllib.request

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
for dep in ['5cd66aa1', 'e70725fe', 'a2d8cfc8', '6a017ec2']:
    url = f'https://{dep}.knox-demand.pages.dev/search-index.json'
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            d = json.load(r)
        pages = d.get('pages', d)
        print(dep, 'search-index pages:', len(pages))
    except Exception as e:
        print(dep, 'search-index error:', repr(e))

# check a soft-404 page on each deployment
for dep in ['5cd66aa1', 'e70725fe', 'a2d8cfc8']:
    url = f'https://{dep}.knox-demand.pages.dev/page100_exterior-exterior-repair-cost.html'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=20) as r:
            html = r.read().decode('utf-8', 'ignore')
        import re
        m = re.search(r'<title>(.*?)</title>', html, flags=re.S|re.I)
        print(dep, 'page100_exterior title:', (m.group(1)[:100] if m else 'NO TITLE'))
    except Exception as e:
        print(dep, 'page100_exterior error:', repr(e))
