import json, re, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36'
si = json.load(open('_live_si.json'))['pages']
paths = [e['slug'] for e in si] + ['about.html', 'glossary.html', 'search.html']

def get(f):
    try:
        req = urllib.request.Request(f'{BASE}/{f}', headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=25) as r:
            h = r.read().decode('utf-8', 'replace')
            return f, {
                'canonical': bool(re.search(r'rel=["\']canonical', h, re.I)),
                'og_url': bool(re.search(r'og:url', h, re.I)),
                'old_host': '49ac77ed' in h,
                'new_host': '5cd66aa1' in h,
                'doubled': 'https://https://' in h,
                'robots_meta': 'robots' in h.lower()[:2000],
            }
    except Exception as e:
        return f, {'err': str(e)}

with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(get, paths))

from collections import Counter
print('pages', len(res))
for k in ['canonical', 'og_url', 'old_host', 'new_host', 'doubled']:
    print(k, sum(1 for _, v in res if v.get(k)))
print('errors', sum(1 for _, v in res if 'err' in v))

for u in ['https://49ac77ed.knox-demand.pages.dev/', 'https://49ac77ed.knox-demand.pages.dev/sitemap.xml']:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': UA}, method='HEAD')
        with urllib.request.urlopen(req, timeout=20) as r:
            print(u, r.status, r.headers.get('content-type'))
    except Exception as e:
        print(u, 'ERR', e)

for u in ['robots.txt', 'sitemap.xml']:
    try:
        req = urllib.request.Request(f'{BASE}/{u}', headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read(500).decode('utf-8', 'replace')
            print(u, r.status, r.headers.get('content-type'), repr(body[:120]))
    except Exception as e:
        print(u, 'ERR', e)