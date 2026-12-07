import re, urllib.request

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
req = urllib.request.Request(BASE + '/page01-afford.html', headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
print('head 2500:\n', html[:2500])
print('\n--- meta robots:', re.findall(r'<meta[^>]+robots[^>]*>', html, re.I))
print('--- canonical:', re.findall(r'<link[^>]+canonical[^>]*>', html, re.I))