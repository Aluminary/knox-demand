import json, os, sys
import requests
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from htmlscan import scan_html

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
HERE = os.path.dirname(os.path.abspath(__file__))
slugs = [p['slug'] for p in json.load(open(os.path.join(HERE, 'live_si.json'), encoding='utf-8'))['pages']]
S = requests.Session()
S.headers.update({'User-Agent': 'Mozilla/5.0 (compatible; KnoxSEOAudit/1.0)'})

def fetch(slug):
    url = BASE + '/' + slug
    try:
        r = S.get(url, timeout=20, allow_redirects=True)
        d = scan_html(r.text)
        return {'slug': slug, 'status': r.status_code, 'bytes': len(r.text), 'final_url': r.url,
                'title': d['title'], 'h1': d['h1'][:1], 'meta': d['meta_desc'], 'ld': d['ld_types']}
    except Exception as e:
        return {'slug': slug, 'error': str(e)}

res = []
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(fetch, s): s for s in slugs}
    for i, f in enumerate(as_completed(futs), 1):
        res.append(f.result())
        if i % 150 == 0:
            print(i, flush=True)

json.dump(res, open(os.path.join(HERE, 'live_html_variants.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('status:', Counter(r.get('status') for r in res))
print('final url changed:', sum(1 for r in res if r.get('final_url','').split('?')[0].rstrip('/').lower() != (BASE + '/' + r['slug']).rstrip('/').lower()))
print('distinct titles:', len({r.get('title') for r in res}))
print('top titles:')
for t, n in Counter(r.get('title') for r in res).most_common(8):
    print(f'  {n:3d}  {t[:100]}')
print('\nnon-200:')
for r in res:
    if r.get('status') != 200:
        print(' ', r['slug'], r.get('status'), r.get('error', ''))
print('\nsample non-200 detail:')
for r in res[:3]:
    print(r)

# random nonexistent path
r = S.get(BASE + '/this-page-does-not-exist-12345', timeout=20, allow_redirects=True)
d = scan_html(r.text)
print('\nrandom missing path:', r.status_code, len(r.text), r.url)
print('title:', d['title'][:120])
print('h1:', d['h1'][:1])
print('meta:', (d['meta_desc'] or '')[:120])