import re, urllib.request
url = 'https://knox-demand.pages.dev/sitemap.xml'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
data = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'replace')
locs = re.findall(r'<loc>(.*?)</loc>', data)
print('sitemap bytes:', len(data))
print('locs:', len(locs))
print('unique:', len(set(locs)))
print('hosts:', sorted(set(u.split('/')[2] for u in locs))[:10])
print('first 3:', locs[:3])
print('last 3:', locs[-3:])
print('has .html:', sum(1 for u in locs if u.endswith('.html')))
print('sample page:', locs[1] if len(locs) > 1 else None)