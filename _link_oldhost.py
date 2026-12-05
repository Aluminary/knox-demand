import json, re, ssl, urllib.request, concurrent.futures, time
from urllib.parse import urlparse, unquote
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
OLD = '5c8052c7.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()

def get(path):
    req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            return r.read().decode('utf-8', 'replace')
    except Exception:
        return ''

def norm(href):
    if not href or href.startswith('#'):
        return None
    p = urlparse(href)
    if p.netloc:
        if p.netloc == OLD:
            return ('OLD', unquote(p.path).lstrip('/'))
        return ('EXT', p.netloc)
    path = unquote(p.path).lstrip('/')
    if path in ('', 'index.html'):
        return ('SELF', 'index.html')
    if path.endswith('.html'):
        return ('SELF', path)
    return ('SELF', path + '.html')

def main():
    pages = json.load(open('search-index.json'))['pages']
    stats = {'old_links': 0, 'no_internal': 0, 'same_internal': 0, 'old_only': 0}
    examples = {}
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(get, p['slug']): p['slug'] for p in pages}
        for i, f in enumerate(concurrent.futures.as_completed(futs), 1):
            txt = f.result()
            src = futs[f]
            hrefs = re.findall(r'href=["\']([^"\']+)["\']', txt, re.I)
            norm_h = [norm(h) for h in hrefs]
            olds = [x for x in norm_h if x and x[0] == 'OLD']
            sames = [x for x in norm_h if x and x[0] == 'SELF']
            if olds:
                stats['old_links'] += 1
                key = tuple(sorted(set(x[1] for x in olds)))
                examples.setdefault(key, src)
            if sames:
                stats['same_internal'] += 1
            if not sames and not olds:
                stats['no_internal'] += 1
            if olds and not sames:
                stats['old_only'] += 1
            if i % 100 == 0:
                print(i, 'done', round(time.time() - t0, 1), 's')
    print(stats)
    print('old link examples:')
    for k, v in list(examples.items())[:10]:
        print(' ', v, k)
    json.dump({'stats': stats, 'examples': {str(k): v for k, v in examples.items()}}, open('_link_oldhost.json', 'w'), indent=1)

if __name__ == '__main__':
    main()