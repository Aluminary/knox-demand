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

def init(slug):
    url = BASE + '/' + slug
    try:
        r = S.get(url, timeout=20, allow_redirects=False)
        return {'slug': slug, 'status': r.status_code, 'location': r.headers.get('location', ''), 'bytes': len(r.content)}
    except Exception as e:
        return {'slug': slug, 'error': str(e)}

res = []
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = {ex.submit(init, s): s for s in slugs}
    for i, f in enumerate(as_completed(futs), 1):
        res.append(f.result())
        if i % 200 == 0:
            print(i, flush=True)

print('initial .html status:', Counter(r.get('status') for r in res))
print('locations:', Counter(r.get('location', '')[:80] for r in res if r.get('status') != 200).most_common(10))
print('non-200 samples:')
for r in res:
    if r.get('status') != 200:
        print(' ', r)
        if sum(1 for x in res if x.get('status') != 200) > 20 and r is res[-1]:
            break
json.dump(res, open(os.path.join(HERE, 'live_html_initial.json'), 'w', encoding='utf-8'), indent=1)