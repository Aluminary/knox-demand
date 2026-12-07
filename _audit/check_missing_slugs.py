import urllib.request, re

for host in ['e70725fe', '5cd66aa1']:
    print('===', host)
    for slug in ['page08-hvac-filter.html', 'page08.html', 'page18-winterize.html', 'search.html']:
        url = f'https://{host}.knox-demand.pages.dev/{slug}'
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            html = urllib.request.urlopen(req, timeout=20).read().decode('utf-8', 'ignore')
            t = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
            print(slug, '200', len(html), (t.group(1).strip()[:70] if t else ''))
        except Exception as e:
            print(slug, 'ERR', getattr(e, 'code', repr(e)))