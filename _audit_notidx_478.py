import json, os, re, ssl, urllib.request, concurrent.futures, time, hashlib

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()
HOMEPAGE_SHA = None

def get(path, timeout=25):
    req = urllib.request.Request(BASE + '/' + path.lstrip('/'), headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return r.status, r.geturl(), r.read()
    except Exception as e:
        return 'ERR', path, b''

def title_of(body):
    txt = body.decode('utf-8', 'replace')
    m = re.search(r'<title[^>]*>(.*?)</title>', txt, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

def main():
    global HOMEPAGE_SHA
    code, final, home_body = get('index.html')
    HOMEPAGE_SHA = hashlib.sha256(home_body).hexdigest()
    print('home sha', HOMEPAGE_SHA[:16], 'len', len(home_body))
    files = [f for f in os.listdir('.') if f.endswith('.html')]
    tempish = set(f for f in files if f.startswith('_') or f.startswith('live_') or f in ('live_home.html','live_p01.html','live_p03.html','live_p19.html','live_page01.html','probe_live.html','search.html','site-deployment.html'))
    real = sorted(f for f in files if f not in tempish)
    in_idx = set(p['slug'] for p in json.load(open('search-index.json'))['pages'])
    notidx = [f for f in real if f not in in_idx]
    print('real', len(real), 'in idx', len(real) - len(notidx), 'not idx', len(notidx))
    out = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(get, f): f for f in notidx}
        for i, f in enumerate(concurrent.futures.as_completed(futs), 1):
            code, final, body = f.result()
            txt = body.decode('utf-8', 'replace') if isinstance(body, bytes) else ''
            t = title_of(body) if isinstance(body, bytes) else ''
            sha = hashlib.sha256(body).hexdigest() if isinstance(body, bytes) else ''
            out.append({'slug': futs[f], 'status': code, 'size': len(body) if isinstance(body, bytes) else 0,
                        'title': t, 'fallback': bool(isinstance(body, bytes) and (sha == HOMEPAGE_SHA or t == 'Knox Demand | Every Homeowner Question, Answered')),
                        'final': final})
            if i % 100 == 0:
                print(i, 'done', round(time.time() - t0, 1), 's')
    json.dump(out, open('_audit_notidx_478.json', 'w'), indent=1)
    print('total', len(out))
    print('fallback', sum(1 for r in out if r['fallback']))
    print('real non-fallback', sum(1 for r in out if not r['fallback']))
    for r in out:
        if not r['fallback']:
            print('  NON-FALLBACK', r['slug'], r['status'], r['size'], r['title'][:100])

if __name__ == '__main__':
    main()