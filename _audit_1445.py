import json, re, os, time, html as htmlmod, csv
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
SI_PATH = 'search-index.json'
OUT_JSON = '_audit_2026-12-04_1445.json'
OUT_CSV = '_audit_2026-12-04_1445.csv'
UA = 'Mozilla/5.0 (compatible; seo-audit/1.0)'
EXTRAS = [
    'about.html', 'glossary.html', 'search.html',
    'page08-electrical.html',
    'page500-story-home-journey.html.html',
    'page501-story-home-fixes-planting.html.html',
]

def strip_tags(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    s = htmlmod.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()

def fetch(path):
    url = BASE + '/' + path.lstrip('/')
    try:
        r = requests.get(url, headers={'User-Agent': UA}, timeout=25, allow_redirects=True)
        return {
            'path': path, 'url': url, 'final_url': r.url, 'status': r.status_code,
            'history': [(h.status_code, h.url) for h in r.history],
            'headers': {k.lower(): v for k, v in r.headers.items()},
            'body': r.text, 'error': None,
        }
    except Exception as e:
        return {'path': path, 'url': url, 'final_url': None, 'status': None,
                'history': [], 'headers': {}, 'body': '', 'error': repr(e)}

def analyze(path, d, home_body, home_title):
    out = {
        'page': path, 'http_initial': d['status'], 'http': d['status'],
        'final_url': d['final_url'], 'redirects': len(d['history']),
        'bytes': len(d['body'].encode('utf-8', 'ignore')),
        'error': d.get('error'), 'content_type': d['headers'].get('content-type'),
        'x_robots': d['headers'].get('x-robots-tag'),
        'title': None, 'title_len': 0,
        'meta': None, 'meta_len': 0, 'meta_status': 'MISSING',
        'h1': None, 'h1_count': 0,
        'schema_types': [], 'schema_count': 0, 'schema_bad': 0,
        'bad_jsonld_host': False, 'canonical': None, 'og_url': None,
        'soft_404': False, 'issues': [],
    }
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

    # Valid meta description: <meta ... name="description" ... content="...">
    mm = re.search(r'<meta\b[^>]*\bname\s*=\s*["\']description["\'][^>]*>', txt, re.I | re.S)
    if mm:
        tag = mm.group(0)
        cm = re.search(r'\bcontent\s*=\s*["\'](.*?)["\']', tag, re.I | re.S)
        if cm:
            out['meta'] = htmlmod.unescape(cm.group(1)).strip()
            out['meta_len'] = len(out['meta'])
            out['meta_status'] = 'OK' if out['meta'] else 'EMPTY'
        else:
            out['meta_status'] = 'MALFORMED_TAG'
    else:
        # Stray name="description" outside a <meta> tag
        if re.search(r'(?<!<meta\b)\bname\s*=\s*["\']description["\']', txt, re.I):
            out['meta_status'] = 'MALFORMED_TAG'
        else:
            out['meta_status'] = 'MISSING'

    h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', txt, re.S | re.I)
    out['h1_count'] = len(h1s)
    if h1s:
        out['h1'] = strip_tags(h1s[0])
    else:
        out['issues'].append('NO_H1')
    if len(h1s) > 1:
        out['issues'].append('MULTI_H1')

    if out['meta_status'] == 'MISSING':
        out['issues'].append('NO_META')
    elif out['meta_status'] != 'OK':
        out['issues'].append('BAD_META_TAG')

    # JSON-LD blocks
    blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', txt, re.S | re.I)
    types = []
    for b in blocks:
        try:
            data = json.loads(b)
            if isinstance(data, dict):
                types.append(data.get('@type'))
            elif isinstance(data, list):
                for x in data:
                    if isinstance(x, dict):
                        types.append(x.get('@type'))
        except Exception:
            out['schema_bad'] += 1
    out['schema_types'] = [t for t in types if t]
    out['schema_count'] = len(blocks)
    if out['schema_bad']:
        out['issues'].append('BAD_JSONLD')
    if 'https://https://' in txt or 'pages.dev.knox-demand.pages.dev' in txt or 'knnx-demand' in txt:
        out['bad_jsonld_host'] = True
        out['issues'].append('BAD_JSONLD_URL')
    if not blocks:
        out['issues'].append('NO_SCHEMA')

    cm = re.search(r'<link\b[^>]*\brel\s*=\s*["\']canonical["\'][^>]*>', txt, re.I)
    if cm:
        hm = re.search(r'\bhref\s*=\s*["\'](.*?)["\']', cm.group(0), re.I | re.S)
        out['canonical'] = htmlmod.unescape(hm.group(1)).strip() if hm else None
    om = re.search(r'<meta\b[^>]*\bproperty\s*=\s*["\']og:url["\'][^>]*>', txt, re.I)
    if om:
        cm2 = re.search(r'\bcontent\s*=\s*["\'](.*?)["\']', om.group(0), re.I | re.S)
        out['og_url'] = htmlmod.unescape(cm2.group(1)).strip() if cm2 else None

    # Soft 404 detection: identical body to homepage (homepage itself is not a soft 404)
    if path != 'index.html' and d['body'] and home_body and d['body'] == home_body:
        out['soft_404'] = True
        out['issues'].append('SOFT_404')
    return out

def main():
    si = json.load(open(SI_PATH, encoding='utf-8'))['pages']
    pages = [p['slug'] for p in si]
    all_pages = list(dict.fromkeys(pages + EXTRAS))

    home = fetch('index.html')
    home_body = home['body']
    home_title = strip_tags(re.search(r'<title[^>]*>(.*?)</title>', home_body, re.S | re.I).group(1)) if '<title' in home_body else ''

    t0 = time.time()
    results = {}
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(fetch, p): p for p in all_pages}
        for i, f in enumerate(as_completed(futs), 1):
            p = futs[f]
            try:
                results[p] = f.result()
            except Exception as e:
                results[p] = {'path': p, 'status': None, 'final_url': None, 'history': [],
                              'headers': {}, 'body': '', 'error': repr(e)}
            if i % 100 == 0:
                print('...', i, '/', len(all_pages), flush=True)
    print('fetched', len(results), 'in', round(time.time() - t0, 1), 's')

    analyzed = {}
    for p in all_pages:
        d = results.get(p) or {'path': p, 'status': None, 'final_url': None, 'history': [],
                              'headers': {}, 'body': '', 'error': 'MISSING_RESULT'}
        analyzed[p] = analyze(p, d, home_body, home_title)

    json.dump(analyzed, open(OUT_JSON, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

    rows = []
    for p in all_pages:
        r = analyzed[p]
        meta = ('OK %d' % r['meta_len']) if r['meta_status'] == 'OK' else r['meta_status']
        schema = ', '.join(r['schema_types']) or 'NONE'
        if r['bad_jsonld_host']:
            schema += ' (BAD_URL)'
        status = 'PASS' if not r['issues'] else 'ISSUES: ' + ', '.join(r['issues'])
        rows.append({
            'Page': p, 'HTTP': r['http'], 'Title': r['title'] or '',
            'H1': r['h1'] or '', 'Meta': meta, 'Schema': schema, 'Status': status,
            'TitleLen': r['title_len'], 'MetaLen': r['meta_len'],
            'H1Count': r['h1_count'], 'SchemaCount': r['schema_count'],
            'Initial': r['http_initial'], 'Redirects': r['redirects'],
            'FinalURL': r['final_url'] or '', 'XRobots': r['x_robots'] or '',
            'Canonical': r['canonical'] or '', 'OGURL': r['og_url'] or '',
            'Soft404': 'YES' if r['soft_404'] else '',
            'Issues': '; '.join(r['issues']),
        })

    with open(OUT_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    def cnt(pred):
        return sum(1 for r in analyzed.values() if pred(r))

    print('\n== HTTP ==')
    print('scope:', len(all_pages), 'SI:', len(pages), 'extras:', len(EXTRAS))
    print('final 200:', cnt(lambda r: r['http'] == 200))
    print('non-200:', [(p, r['http'], r['error']) for p, r in analyzed.items() if r['http'] != 200])
    print('initial non-200:', [(p, r['http_initial']) for p, r in analyzed.items() if r['http_initial'] != 200][:10])
    print('redirects:', cnt(lambda r: r['redirects'] > 0))

    print('\n== STRUCTURE ==')
    print('no title:', cnt(lambda r: not r['title']))
    print('h1 != 1:', [(p, r['h1_count']) for p, r in analyzed.items() if r['h1_count'] != 1])
    print('no schema:', cnt(lambda r: r['schema_count'] == 0))
    print('bad jsonld:', [(p, r['schema_bad'], r['bad_jsonld_host']) for p, r in analyzed.items() if r['schema_bad'] or r['bad_jsonld_host']])
    print('no canonical:', cnt(lambda r: not r['canonical']))
    print('x-robots noindex:', cnt(lambda r: 'noindex' in (r['x_robots'] or '').lower()))

    print('\n== META ==')
    print('OK:', cnt(lambda r: r['meta_status'] == 'OK'))
    print('MALFORMED:', [(p, r['meta_status']) for p, r in analyzed.items() if r['meta_status'] == 'MALFORMED_TAG'])
    print('MISSING:', [(p, r['meta_status']) for p, r in analyzed.items() if r['meta_status'] == 'MISSING'])
    print('OK <120:', cnt(lambda r: r['meta_status'] == 'OK' and r['meta_len'] < 120))

    print('\n== SOFT 404 ==')
    print([(p, r['http'], r['bytes']) for p, r in analyzed.items() if r['soft_404']])

    print('\n== ISSUES ==')
    flagged = [(p, r['http'], r['issues']) for p, r in analyzed.items() if r['issues']]
    print('flagged:', len(flagged))
    for p, h, iss in sorted(flagged, key=lambda x: str(x[0])):
        print(p, h, iss)

    print('\n== SEARCH INDEX ==')
    si_slugs = set(p['slug'] for p in si)
    print('entries:', len(si), 'unique:', len(si_slugs))
    print('SI not 200:', [s for s in si_slugs if analyzed.get(s, {}).get('http') != 200])
    print('content HTML not in SI:', [p for p in EXTRAS if p not in si_slugs])
    print('SI empty descriptions:', sum(1 for p in si if not (p.get('description') or '').strip()))
    print('SI unique titles:', len(set(p.get('title') for p in si)))

    print('\n== EXTRA FILES ==')
    for f in ['sitemap.xml', 'robots.txt']:
        d = fetch(f)
        ct = d['headers'].get('content-type', '')
        first = d['body'][:80].replace('\n', ' ')
        print(f, d['status'], ct, len(d['body']), repr(first[:80]))

if __name__ == '__main__':
    main()