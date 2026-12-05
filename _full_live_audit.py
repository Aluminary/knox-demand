import json, os, re, ssl, html, urllib.request, concurrent.futures, time, csv

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()
HOMEPAGE_SLUG = 'index.html'

def fetch(path, timeout=25):
    url = BASE + '/' + path.lstrip('/')
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,application/xhtml+xml,*/*;q=0.8', 'Accept-Language': 'en-US,en;q=0.9'})
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        return e.code, url, b''
    except Exception as e:
        return 'ERR', url, str(e).encode()

def clean(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    s = html.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()

def parse(body):
    txt = body.decode('utf-8', 'replace')
    title = ''
    m = re.search(r'<title[^>]*>(.*?)</title>', txt, re.S | re.I)
    if m:
        title = clean(m.group(1))
    desc = ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', txt, re.I)
    if m:
        tag = m.group(0)
        dm = re.search(r'content=["\'](.*?)["\']', tag, re.S | re.I)
        if dm:
            desc = html.unescape(dm.group(1)).strip()
    h1s = [clean(x) for x in re.findall(r'<h1[^>]*>(.*?)</h1>', txt, re.S | re.I)]
    h1s = [x for x in h1s if x]
    lds = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', txt, re.S | re.I)
    ld_valid = 0
    ld_invalid = 0
    types = []
    for raw in lds:
        try:
            obj = json.loads(raw.strip())
            ld_valid += 1
            if isinstance(obj, dict):
                t = obj.get('@type')
                if isinstance(t, list):
                    types.extend(t)
                elif t:
                    types.append(t)
            elif isinstance(obj, list):
                for o in obj:
                    if isinstance(o, dict) and o.get('@type'):
                        types.append(o['@type'])
        except Exception:
            ld_invalid += 1
    canon = ''
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', txt, re.I)
    if m:
        cm = re.search(r'href=["\'](.*?)["\']', m.group(0), re.I)
        if cm:
            canon = html.unescape(cm.group(1))
    og = {}
    for key in ('og:title', 'og:description', 'og:url'):
        m = re.search(r'<meta[^>]+property=["\']' + re.escape(key) + r'["\'][^>]*content=["\'](.*?)["\']', txt, re.S | re.I)
        if m:
            og[key] = html.unescape(m.group(1))
    words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", re.sub(r'<script.*?</script>|<style.*?</style>', ' ', txt, flags=re.S | re.I)))
    return {
        'title': title, 'meta': desc, 'h1s': h1s, 'h1': h1s[0] if h1s else '',
        'h1_count': len(h1s), 'ld_blocks': len(lds), 'ld_valid': ld_valid, 'ld_invalid': ld_invalid,
        'ld_types': types, 'canonical': canon, 'og': og, 'words': words, 'len': len(txt),
        'fallback_homepage': False, 'body_sha': None,
    }

def audit_one(entry):
    slug = entry['slug']
    code, final, body = fetch(slug)
    if isinstance(body, bytes):
        info = parse(body)
        info['body_sha'] = __import__('hashlib').sha256(body).hexdigest()[:16]
        info['size'] = len(body)
    else:
        info = {'title': '', 'meta': '', 'h1s': [], 'h1': '', 'h1_count': 0, 'ld_blocks': 0,
                'ld_valid': 0, 'ld_invalid': 0, 'ld_types': [], 'canonical': '', 'og': {}, 'words': 0, 'len': 0, 'body_sha': None, 'size': 0}
    info.update({'slug': slug, 'si_title': entry.get('title', ''), 'si_desc': entry.get('description', ''), 'status': code, 'final': final})
    return info

def main():
    pages = json.load(open('search-index.json'))['pages']
    print('auditing', len(pages), 'pages...')
    results = []
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(audit_one, p): p for p in pages}
        for i, f in enumerate(concurrent.futures.as_completed(futs), 1):
            try:
                results.append(f.result())
            except Exception as e:
                results.append({'slug': futs[f]['slug'], 'status': 'ERR', 'error': str(e)})
            if i % 100 == 0:
                print(i, 'done', round(time.time() - t0, 1), 's')
    results.sort(key=lambda r: r.get('slug', ''))
    json.dump(results, open('_audit_live_692.json', 'w'), indent=1)
    # summary
    from collections import Counter
    statuses = Counter(str(r.get('status')) for r in results)
    print('statuses', statuses)
    print('elapsed', round(time.time() - t0, 1))
    print('with title', sum(1 for r in results if r.get('title')))
    print('with meta', sum(1 for r in results if r.get('meta')))
    print('with h1', sum(1 for r in results if r.get('h1')))
    print('with ld', sum(1 for r in results if r.get('ld_valid') > 0))
    print('ld invalid', sum(r.get('ld_invalid', 0) for r in results))
    print('fallback homepage', sum(1 for r in results if r.get('fallback_homepage') or (r.get('size', 0) and r.get('size') < 8000 and r.get('title', '').startswith('Knox Demand | Every Homeowner'))))

if __name__ == '__main__':
    main()