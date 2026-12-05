import re, urllib.request
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
for f in ['page19-bed-bug-bites.html', 'page04-hvac-filter.html']:
    h = urllib.request.urlopen(urllib.request.Request(BASE + '/' + f, headers={'User-Agent': UA}), timeout=20).read().decode('utf-8', 'replace')
    print('=====', f, 'len', len(h))
    print('hosts:', sorted(set(re.findall(r'https?://[a-z0-9.-]*knox-demand\.pages\.dev', h)))[:10])
    print('canonical:', re.findall(r'<link[^>]+rel="canonical"[^>]*>', h)[:2])
    print('og:', re.findall(r'<meta property="og:[^>]+>', h)[:4])
    print('desc:', re.findall(r'<meta name="description"[^>]*>', h)[:1])
    print('h1:', re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S | re.I)[:1])
    print('ld:', re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)[:1])