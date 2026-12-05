import re, urllib.request
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
for f in ['search.html', 'about.html']:
    h = urllib.request.urlopen(urllib.request.Request(BASE + '/' + f, headers={'User-Agent': UA}), timeout=20).read().decode('utf-8', 'replace')
    print('=====', f, len(h))
    print('meta robots:', re.findall(r'<meta name="robots"[^>]*>', h, re.I))
    print('canonical:', re.findall(r'<link[^>]+rel="canonical"[^>]*>', h, re.I))
    print('h1:', re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S|re.I)[:2])
    print('title:', re.findall(r'<title>(.*?)</title>', h, re.S|re.I)[:1])