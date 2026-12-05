import json, http.client, ssl
from concurrent.futures import ThreadPoolExecutor, as_completed

HOST = "5cd66aa1.knox-demand.pages.dev"
D = json.load(open('content/search-index.json'))
pages = D['pages'] if isinstance(D, dict) and 'pages' in D else D
slugs = [p['slug'] for p in pages if p.get('slug')]

def check(path):
    ctx = ssl.create_default_context()
    try:
        c = http.client.HTTPSConnection(HOST, timeout=15, context=ctx)
        c.request("GET", path, headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "identity"})
        r = c.getresponse()
        body = r.read(1024)
        loc = r.getheader("Location")
        c.close()
        return r.status, loc
    except Exception as e:
        return 0, str(e)

jobs = [(s, "/" + s) for s in slugs] + [(s, "/" + (s[:-5] if s.endswith('.html') else s)) for s in slugs]
res = {}
with ThreadPoolExecutor(max_workers=12) as ex:
    futs = {ex.submit(check, p): (s, p) for s, p in jobs}
    for i, f in enumerate(as_completed(futs), 1):
        s, p = futs[f]
        try: res[(s, p)] = f.result()
        except Exception as e: res[(s, p)] = (0, str(e))
        if i % 200 == 0: print('done', i, flush=True)
from collections import Counter
print('html statuses', Counter(res[(s, '/' + s)][0] for s in slugs))
print('plain statuses', Counter(res[(s, '/' + (s[:-5] if s.endswith('.html') else s))][0] for s in slugs))
print('html 308 slugs', [s for s in slugs if res[(s, '/' + s)][0] == 308])
print('html 200 slugs', [s for s in slugs if res[(s, '/' + s)][0] == 200])
print('plain non200', [(s, res[(s, '/' + (s[:-5] if s.endswith('.html') else s))]) for s in slugs if res[(s, '/' + (s[:-5] if s.endswith('.html') else s))][0] != 200])
json.dump({f'{s}|{p}': v for (s, p), v in res.items()}, open('audit_cron_status.json', 'w'), indent=1)