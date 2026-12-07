import json, os, re
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
res = json.load(open(os.path.join(HERE, 'extras_all.json'), encoding='utf-8'))
print('extras:', len(res))
print('status:', Counter(r.get('status') for r in res))
print('bytes:', Counter(r.get('bytes') for r in res).most_common(10))
print('distinct titles:', len({r.get('title') for r in res}))
print('distinct h1:', Counter(tuple(r.get('h1') or []) for r in res).most_common(5))
print('distinct meta:', len({r.get('meta') for r in res}))
print('meta top:', Counter(r.get('meta') for r in res).most_common(3))
print('ld types:', Counter(tuple(r.get('ld') or []) for r in res).most_common(5))

# inspect page08 body for soft-404 markers
import requests
S = requests.Session()
S.headers.update({'User-Agent': 'Mozilla/5.0'})
r = S.get('https://5cd66aa1.knox-demand.pages.dev/page08-electrical', timeout=20)
h = r.text
print('\npage08 status', r.status_code, 'bytes', len(h))
for pat in ['not found', 'Not Found', 'page doesn', "doesn't exist", '404', 'Every Homeowner Question']:
    print(f'  {pat!r}:', h.lower().count(pat.lower()))
print('title:', re.search(r'<title[^>]*>(.*?)</title>', h, re.S|re.I).group(1).strip()[:120])
print('h1s:', re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S|re.I)[:3])
print('meta desc:', re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I).group(0)[:300] if re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', h, re.I) else 'MISSING')
print('first 500 body:', re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))[:500])