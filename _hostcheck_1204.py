import json, re, urllib.request
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
h = urllib.request.urlopen(urllib.request.Request(BASE + '/page01-afford.html', headers={'User-Agent': UA}), timeout=20).read().decode('utf-8', 'replace')
print('49ac77ed occurrences:', h.count('49ac77ed'))
print('5cd66aa1 occurrences:', h.count('5cd66aa1'))
for m in re.finditer(r'49ac77ed', h):
    print('...', h[max(0,m.start()-120):m.end()+120].replace('\n',' ')[:300])
    break
print('canonical:', re.findall(r'<link[^>]+rel="canonical"[^>]*>', h)[:2])
print('robots:')
try:
    print(urllib.request.urlopen(urllib.request.Request(BASE + '/robots.txt', headers={'User-Agent': UA}), timeout=20).read().decode()[:1000])
except Exception as e:
    print('ERR', e)