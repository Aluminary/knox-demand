import json, os, re, ssl, urllib.request, concurrent.futures, time, hashlib

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()
HOMEPAGE_TITLE = 'Knox Demand | Every Homeowner Question, Answered'

def fetch(path, timeout=25):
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
    pages = json.load(open('search-index.json'))['pages']
    in_idx = set(p['slug'] for p in pages)
    local_pages = sorted(f for f in os.listdir('.') if re.match(r'^page\d{3}[_-]', f))
    missing = [f for f in local_pages if f not in in_idx]
    print('checking', len(missing), 'tracked pageNNN not in search-index...')
    out = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(fetch, f): f for f in missing}
        for i, f in enumerate(concurrent.futures.as_completed(futs), 1):
            code, final, body = f.result()
            slug = futs[f]
            txt = body.decode('utf-8', 'replace') if isinstance(body, bytes) else ''
            t = title_of(body) if isinstance(body, bytes) else ''
            out.append({'slug': slug, 'status': code, 'size': len(body) if isinstance(body, bytes) else 0,
                        'title': t, 'fallback': t == HOMEPAGE_TITLE, 'final': final})
            if i % 100 == 0:
                print(i, 'done', round(time.time() - t0, 1), 's')
    json.dump(out, open('_audit_missing_394.json', 'w'), indent=1)
    print('total', len(out))
    print('statuses', {s: sum(1 for r in out if str(r['status']) == s) for s in set(str(r['status']) for r in out)})
    print('fallback homepage', sum(1 for r in out if r['fallback']))
    print('non-fallback', sum(1 for r in out if not r['fallback']))
    for r in out:
        if not r['fallback']:
            print('  NON-FALLBACK', r['slug'], r['status'], r['size'], r['title'][:100])

if __name__ == '__main__':
    main()