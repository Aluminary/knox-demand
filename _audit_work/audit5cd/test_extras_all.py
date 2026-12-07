import json, os, re, sys
import requests
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from htmlscan import scan_html

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
root = r'C:\Users\Nathans first comput\knox'
HERE = os.path.dirname(os.path.abspath(__file__))
idx = {p['slug'] for p in json.load(open(os.path.join(HERE, 'live_si.json'), encoding='utf-8'))['pages']}

allhtml = [f for f in os.listdir(root) if f.lower().endswith('.html') and not f.startswith('_')]
pagefiles = [f for f in allhtml if f == 'index.html' or re.match(r'^page\d+.*\.html$', f, re.I)]
extras = sorted(set(pagefiles) - idx)
print('extras to test:', len(extras))

S = requests.Session()
S.headers.update({'User-Agent': 'Mozilla/5.0 (compatible; KnoxSEOAudit/1.0)'})

def fetch(slug):
    url = BASE + '/' + (slug[:-5] if slug.lower().endswith('.html') else slug)
    try:
        r = S.get(url, timeout=20, allow_redirects=True)
        d = scan_html(r.text)
        return {'slug': slug, 'status': r.status_code, 'bytes': len(r.text), 'final_url': r.url,
                'title': d['title'], 'h1': d['h1'][:1], 'meta': d['meta_desc'], 'ld': d['ld_types']}
    except Exception as e:
        return {'slug': slug, 'error': str(e)}

res = []
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(fetch, s): s for s in extras}
    for i, f in enumerate(as_completed(futs), 1):
        res.append(f.result())
        if i % 100 == 0:
            print(i, flush=True)

json.dump(res, open(os.path.join(HERE, 'extras_all.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('done', len(res))
print('status:', Counter(r.get('status') for r in res))
print('errors:', sum(1 for r in res if 'error' in r))
print('distinct titles:', len({r.get('title') for r in res}))
print('top titles:')
for t, n in Counter(r.get('title') for r in res).most_common(10):
    print(f'  {n:3d}  {t[:100]}')
print('homepage-like (title contains Every Homeowner Question):', sum(1 for r in res if 'Every Homeowner Question' in (r.get('title') or '')))
print('non-200 examples:')
for r in res:
    if r.get('status') != 200:
        print(' ', r)