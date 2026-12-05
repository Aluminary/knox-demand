import json, os, re, ssl, urllib.request, concurrent.futures, time, hashlib
from urllib.parse import urljoin, urlparse, unquote

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()

def get(path, timeout=25):
    req = urllib.request.Request(BASE + '/' + path.lstrip('/'), headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return r.status, r.read()
    except Exception:
        return 'ERR', b''

def norm(href):
    if not href or href.startswith(('#', 'mailto:', 'tel:', 'http://', 'https://')):
        return None
    p = urlparse(href)
    if p.netloc and p.netloc not in ('5cd66aa1.knox-demand.pages.dev',):
        return None
    path = unquote(p.path).lstrip('/')
    if path in ('', 'index.html'):
        return 'index.html'
    if path.endswith('.html'):
        return path
    # clean URL -> try adding .html
    return path + '.html'

def main():
    pages = json.load(open('search-index.json'))['pages']
    in_idx = set(p['slug'] for p in pages)
    indeg = {s: 0 for s in in_idx}
    targets = set()
    missing_targets = set()
    ext = set()
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(get, p['slug']): p['slug'] for p in pages}
        for i, f in enumerate(concurrent.futures.as_completed(futs), 1):
            code, body = f.result()
            txt = body.decode('utf-8', 'replace') if isinstance(body, bytes) else ''
            src = futs[f]
            for href in re.findall(r'href=["\']([^"\']+)["\']', txt, re.I):
                n = norm(href)
                if n is None:
                    if href.startswith('http') and 'knox-demand.pages.dev' in href:
                        ext.add(href)
                    continue
                targets.add(n)
                if n in in_idx:
                    indeg[n] += 1
                else:
                    missing_targets.add(n)
            if i % 100 == 0:
                print(i, 'done', round(time.time() - t0, 1), 's')
    print('pages', len(pages))
    print('unique internal targets', len(targets))
    print('targets in index', len(targets & in_idx))
    print('targets not in index', len(targets - in_idx))
    print('sample missing targets', sorted(missing_targets)[:40])
    orphans = [s for s in in_idx if indeg[s] == 0]
    print('orphans (no internal inbound links)', len(orphans))
    print('orphan sample', orphans[:30])
    print('indegree 0-1', sum(1 for s in in_idx if indeg[s] <= 1))
    print('top linked', sorted(indeg.items(), key=lambda x: -x[1])[:10])
    json.dump({'indeg': indeg, 'targets': sorted(targets), 'missing_targets': sorted(missing_targets), 'orphans': orphans}, open('_link_graph.json', 'w'), indent=1)

if __name__ == '__main__':
    main()