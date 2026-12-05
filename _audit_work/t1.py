import re, sys, json
for f in sys.argv[1:]:
    h = open(f, encoding='utf-8', errors='ignore').read()
    print('=' * 25, f, len(h))
    print('title:', re.findall(r'<title[^>]*>(.*?)</title>', h, re.S | re.I)[:1])
    print('h1:', [re.sub(r'\s+', ' ', x) for x in re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S | re.I)][:3])
    print('canonical:', re.findall(r'<link[^>]+rel=["\']?canonical["\']?[^>]*>', h, re.I)[:1])
    print('robots meta:', re.findall(r'<meta[^>]+robots[^>]*>', h, re.I)[:1])
    print('has .html refs:', len(re.findall(r'\.html["\']', h)))
    print('has clean-slug refs:', len(re.findall(r'href="/(?!https?://)(?!https://)[^"]*?/"', h)) if 'href="' in h else 0)
