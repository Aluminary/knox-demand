import re, urllib.request

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
req = urllib.request.Request(BASE + '/page01-afford.html', headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
i = html.find('description')
print(repr(html[i-120:i+300]))
print('count <meta name="description":', html.lower().count('<meta name="description"'))
print('count name="description":', html.lower().count('name="description"'))
print('count <meta :', html.lower().count('<meta'))