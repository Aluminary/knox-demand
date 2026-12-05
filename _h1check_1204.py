import re, urllib.request
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
for f in ['page01-afford.html', 'page03-leaky-faucet.html', 'page04-hvac-filter.html', 'page18-winterize.html']:
    h = urllib.request.urlopen(urllib.request.Request(BASE + '/' + f, headers={'User-Agent': UA}), timeout=20).read().decode('utf-8', 'replace')
    print('=====', f, 'len', len(h))
    print('H1s:', re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S | re.I))
    print('h1 count:', len(re.findall(r'<h1', h, re.I)))
    i = h.lower().find('<h1')
    print('snippet:', re.sub(r'\s+', ' ', h[i:i+400]))