"""SEO audit for Knox Demand: crawl every page, check HTTP/title/meta/H1/schema/SI."""
import json, re, os, sys, time, html as htmlmod
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
SI_PATH = 'search-index.json'
OUT_JSON = '_audit_live_1204.json'
OUT_CSV = '_audit_live_1204.csv'
UA = 'Mozilla/5.0 (compatible; seo-audit/1.0; +https://5cd66aa1.knox-demand.pages.dev/)'
EXTRAS = ['about.html', 'glossary.html', 'search.html', 'page08-electrical.html']


def strip_tags(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    s = htmlmod.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()


def fetch(path):
    url = BASE + '/' + path.lstrip('/')
    try:
        r = requests.get(url, headers={'User-Agent': UA}, timeout=30, allow_redirects=True)
        return {'path': path, 'url': url, 'final_url': r.url, 'status': r.status_code,
                'history': [(h.status_code, h.url) for h in r.history],
                'headers': {k.lower(): v for k, v in r.headers.items()},
                'body': r.text, 'error': None}
    except Exception as e:
        return {'path': path, 'url': url, 'final_url': None, 'status': None,
                'history': [], 'headers': {}, 'body': '', 'error': repr(e)}


def extract_schema_types(doc):
    """Return (list of types, count, malformed count)."""
    types, bad = [], 0
    for m in re.finditer(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
                         doc, re.S | re.I):
        raw = m.group(1).strip()
        if not raw:
            continue
        try:
            obj = json.loads(raw)
        except Exception:
            bad += 1
            continue
        if isinstance(obj, dict):
            types.append(obj.get('@type', 'Unknown'))
        elif isinstance(obj, list):
            for o in obj:
                if isinstance(o, dict):
                    types.append(o.get('@type', 'Unknown'))
    return types, len(types), bad


def analyze(path, d):
    out = {'page': path, 'http': d['status'], 'final_url': d['final_url'],
           'redirects': len(d['history']), 'bytes': len(d['body'].encode('utf-8', 'ignore')),
           'title': None, 'title_len': 0, 'meta': None, 'meta_len': 0, 'h1': None,
           'h1_count': 0, 'schema_types': [], 'schema_count': 0, 'schema_bad': 0,
           'canonical': None, 'og_url': None, 'issues': []}
    txt = d['body']
    if d['error']:
        out['issues'].append('FETCH_ERROR')
        return out
    if d['status'] != 200:
        out['issues'].append('HTTP_%s' % d['status'])

    m = re.search(r'<title[^>]*>(.*?)</title>', txt, re.S | re.I)
    if m:
        out['title'] = strip_tags(m.group(1))
        out['title_len'] = len(out['title'])
    else:
        out['issues'].append('NO_TITLE')

    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', txt, re.S | re.I)
    if not m:  # order may be content-first
        m = re.search(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']', txt, re.S | re.I)
    if m:
        out['meta'] = htmlmod.unescape(strip_tags(m.group(1)))
        out['meta_len'] = len(out['meta'])
    else:
        out['issues'].append('NO_META')

    hs = re.findall(r'<h1[^>]*>(.*?)</h1>', txt, re.S | re.I)
    out['h1_count'] = len(hs)
    if hs:
        out['h1'] = strip_tags(hs[0])
    else:
        out['issues'].append('NO_H1')
    if len(hs) > 1:
        out['issues'].append('MULTI_H1')

    types, cnt, bad = extract_schema_types(txt)
    out['schema_types'] = types
    out['schema_count'] = cnt
    out['schema_bad'] = bad
    if cnt == 0:
        out['issues'].append('NO_SCHEMA')
    if bad:
        out['issues'].append('BAD_JSONLD')
    if 'WebPage' not in types and types:
        out['issues'].append('NO_WEBPAGE_TYPE')

    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*href=["\'](.*?)["\']', txt, re.I)
    if m:
        out['canonical'] = m.group(1)
    m = re.search(r'<meta[^>]+property=["\']og:url["\'][^>]*content=["\'](.*?)["\']', txt, re.S | re.I)
    if m:
        out['og_url'] = m.group(1)

    # soft 404: homepage served for a nested URL
    if d['status'] == 200 and out['title']:
        if out['title'].strip().lower() in ('knox demand | every homeowner question, answered', '404 not found'):
            out['issues'].append('SOFT_404')
    return out


def main():
    # 1) search index = canonical page list
    try:
        r = requests.get(BASE + '/' + SI_PATH, headers={'User-Agent': UA}, timeout=40)
        si = r.json()
    except Exception as e:
        print('FAILED to fetch search-index.json:', e)
        sys.exit(1)

    pages = si.get('pages', []) if isinstance(si, dict) else si
    si_slugs = set(p.get('slug') for p in pages if p.get('slug'))
    print('search-index pages: %d' % len(si_slugs))

    targets = sorted(si_slugs) + [e for e in EXTRAS if e not in si_slugs]

    results = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(fetch, p): p for p in targets}
        for i, f in enumerate(as_completed(futs)):
            p = futs[f]
            try:
                d = f.result()
            except Exception as e:
                d = {'path': p, 'status': None, 'body': '', 'error': repr(e), 'history': [], 'headers': {}, 'final_url': None}
            results.append(analyze(p, d))
            if (i + 1) % 50 == 0:
                print('  crawled %d/%d' % (i + 1, len(targets)), flush=True)

    results.sort(key=lambda x: x['page'])
    with open(OUT_JSON, 'w') as fh:
        json.dump(results, fh, indent=1)

    with open(OUT_CSV, 'w', newline='') as fh:
        import csv as _csv
        w = _csv.writer(fh)
        w.writerow(['page', 'http', 'title_len', 'meta_len', 'h1_count', 'schema_count',
                    'schema_types', 'status', 'issues'])
        for x in results:
            w.writerow([x['page'], x['http'], x['title_len'], x['meta_len'], x['h1_count'],
                        x['schema_count'], '|'.join(map(str, x['schema_types'])), 'OK' if not x['issues'] else ';'.join(x['issues'])])

    bad = [x for x in results if x['issues']]
    print('\n=== TOTALS ===')
    print('pages audited: %d   with issues: %d   clean: %d' % (len(results), len(bad), len(results) - len(bad)))
    from collections import Counter
    c = Counter()
    for x in bad:
        for i in x['issues']:
            c[i] += 1
    print('issue breakdown: %s' % dict(c))
    for x in bad[:40]:
        print('  %-50s %-4s %s' % (x['page'], x['http'], x['issues']))
    print('\nwrote', OUT_JSON, OUT_CSV)


main()