import re, urllib.request

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
for slug in ['page01-afford.html', 'page02-preapproval.html', 'page04-hvac-filter.html']:
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    print('='*20, slug, 'bytes', len(html))
    for m in re.finditer(r'<h1[^>]*>(.*?)</h1>', html, re.S | re.I):
        print('H1:', repr(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', m.group(1))).strip()))
    print('title:', re.search(r'<title[^>]*>(.*?)</title>', html, re.S|re.I).group(1).strip())