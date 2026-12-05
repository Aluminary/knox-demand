import json, re, csv, time, html as htmlmod
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
SI_PATH = 'search-index.json'
OUT_JSON = '_audit_2026-12-04_1400.json'
OUT_CSV = '_audit_2026-12-04_1400.csv'

UA = 'Mozilla/5.0 (compatible; seo-audit/1.0)'

def strip_tags(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    s = htmlmod.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()

def get(path):
    url = BASE + '/' + path.lstrip('/')
    try:
        r = requests.get(url, headers={'User-Agent': UA}, timeout=25, allow_redirects=True)
        return {
            'path': path,
            'url': url,
            'final_url': r.url,
            'status': r.status_code,
            'history': [(h.status_code, h.url) for h in r.history],
            'headers': {k.lower(): v for k, v in r.headers.items()},
            'body': r.text,
            'error': None,
        }
    except Exception as e:
        return {'path': path, 'url': url, 'final_url': None, 'status': None,
                'history': [], 'headers': {}, 'body': '', 'error': repr(e)}

def audit_page(path):
    d = get(path)
    out = {
        'page': path,
        'http': d['status'],
        'final_url': d['final_url'],
        'redirects': d['history'],
        'bytes': len(d['body'].encode('utf-8', 'ignore')),
        'error': d.get('error'),
        'x_robots': d['headers'].get('x-robots-tag'),
        'content_type': d['headers'].get('content-type'),
        'title': None, 'title_len': 0,
        'meta': None, 'meta_len': 0, 'meta_status': 'MISSING',
        'h1': None, 'h1_count': 0,
        'schema_types': [], 'schema_count': 0, 'schema_bad': 0, 'bad_jsonld_host': False,
        'canonical': None, 'og_url': None,
        'issues': [],
    }
    txt = d['body']
    if d['error']:
        out['issues'].append('FETCH_ERROR')
        return out

    m = re.search(r'<title[^>]*>(.*?)</title>', txt, re.S | re.I)
    if m:
        out['title'] = strip_tags(m.group(1))
        out['title_len'] = len(out['title'])
    else:
        out['issues'].append('NO_TITLE')

    # valid meta description
    mm = re.search(r'<meta\s+[^>]*?name\s*=\s*["\']description["\'][^>]*>', txt, re.I | re.S)
    if mm:
        tag = mm.group(0)
        cm = re.search(r'content\s*=\s*["\'](.*?)["\']', tag, re.I | re.S)
        if cm:
            out['meta'] = htmlmod.unescape(cm.group(1)).strip()
            out['meta_len'] = len(out['meta'])
            out['meta_status'] = 'OK' if out['meta'] else 'EMPTY'
        else:
            out['meta_status'] = 'MALFORMED_TAG'
    else:
        # detect a stray name="description" without <meta
        if re.search(r'(?<!<meta)\bname\s*=\s*["\']description["\']', txt, re.I):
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
    if out['meta'] is not None and 0 < len(out['meta']) < 120:
        out['meta_short'] = True

    # JSON-LD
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
    if 'https://https://' in txt:
        out['bad_jsonld_host'] = True
        out['issues'].append('BAD_JSONLD_URL')
    if not blocks:
        out['issues'].append('NO_SCHEMA')

    cm = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', txt, re.I)
    out['canonical'] = re.search(r'href=["\'](.*?)["\']', cm.group(0), re.I).group(1) if cm else None
    om = re.search(r'<meta[^>]+property=["\']og:url["\'][^>]*>', txt, re.I)
    out['og_url'] = re.search(r'content=["\'](.*?)["\']', om.group(0), re.I).group(1) if om else None

    if out['x_robots'] and 'noindex' in out['x_robots'].lower():
        out['noindex_header'] = True
    if out['canonical'] is None:
        out['no_canonical'] = True
    if out['http'] != 200:
        out['issues'].append('HTTP_%s' % out['http'])
    return out

def main():
    si = json.load(open(SI_PATH, encoding='utf-8'))['pages']
    pages = [p['slug'] for p in si]
    # utility / non-indexed pages worth probing
    extras = ['search.html', 'about.html', 'glossary.html',
              'page08-electrical.html',
              'page500-story-home-journey.html.html',
              'page501-story-home-fixes-planting.html.html',
              'sitemap.xml', 'robots.txt']
    all_pages = pages + extras
    results = {}
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(audit_page, p): p for p in all_pages}
        for i, f in enumerate(as_completed(futs), 1):
            p = futs[f]
            try:
                results[p] = f.result()
            except Exception as e:
                results[p] = {'page': p, 'http': None, 'error': repr(e), 'issues': ['FETCH_ERROR']}
            if i % 100 == 0:
                print('...', i, '/', len(all_pages), flush=True)
    print('fetched', len(results), 'in', round(time.time() - t0, 1), 's')

    json.dump(results, open(OUT_JSON, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

    rows = []
    for p in all_pages:
        r = results.get(p, {'page': p, 'http': None, 'issues': ['MISSING_RESULT']})
        rows.append({
            'Page': r.get('page'),
            'HTTP': r.get('http'),
            'Title': r.get('title') or '',
            'H1': r.get('h1') or '',
            'Meta': ('OK %d' % r['meta_len']) if r.get('meta_status') == 'OK' else (r.get('meta_status') or 'MISSING'),
            'Schema': ', '.join(r.get('schema_types') or []) or 'NONE',
            'Status': 'PASS' if (r.get('http') == 200 and not r.get('issues')) else 'ISSUES: ' + ', '.join(r.get('issues') or []),
            'MetaLen': r.get('meta_len') or 0,
            'TitleLen': r.get('title_len') or 0,
            'H1Count': r.get('h1_count'),
            'SchemaCount': r.get('schema_count'),
            'FinalURL': r.get('final_url') or '',
            'Issues': '; '.join(r.get('issues') or []),
        })

    with open(OUT_CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # aggregates
    def count(pred):
        return sum(1 for r in results.values() if pred(r))
    print('\n== HTTP ==')
    print('pages probed:', len(results))
    print('200:', count(lambda r: r.get('http') == 200))
    print('non-200:', [(r.get('page'), r.get('http'), r.get('error')) for r in results.values() if r.get('http') != 200])
    print('x-robots noindex:', count(lambda r: 'noindex' in (r.get('x_robots') or '').lower()))
    print('\n== STRUCTURE ==')
    print('no title:', count(lambda r: not r.get('title')))
    h1bad = [(r['page'], r.get('h1_count')) for r in results.values() if r.get('h1_count') != 1]
    print('h1 count != 1:', len(h1bad), h1bad[:50])
    print('no schema:', count(lambda r: r.get('schema_count', 0) == 0))
    print('bad jsonld:', count(lambda r: r.get('schema_bad', 0) > 0 or r.get('bad_jsonld_host')))
    print('no canonical:', count(lambda r: r.get('no_canonical')))
    print('x-robots noindex header:', count(lambda r: r.get('noindex_header')))
    print('\n== META ==')
    print('meta OK:', count(lambda r: r.get('meta_status') == 'OK'))
    print('meta missing/malformed:', [(r['page'], r.get('meta_status')) for r in results.values() if r.get('meta_status') not in (None, 'OK')])
    print('meta <120:', count(lambda r: r.get('meta_len', 0) < 120))
    print('\n== ISSUES BY PAGE (non-empty) ==')
    flagged = [(r['page'], r.get('http'), r.get('issues')) for r in results.values() if r.get('issues')]
    print('flagged pages:', len(flagged))
    for p, h, iss in sorted(flagged, key=lambda x: str(x[0])):
        print(p, h, iss)

    # search index coverage
    si_slugs = set(p['slug'] for p in si)
    live_slugs = set(pages)
    print('\n== SEARCH INDEX ==')
    print('entries:', len(si), 'unique:', len(si_slugs))
    print('missing local/live 200:', [s for s in si_slugs if results.get(s, {}).get('http') != 200])
    print('content html not in SI (extras):', [p for p in extras if p not in si_slugs])
    descs = sum(1 for p in si if p.get('description'))
    print('SI entries with non-empty description:', descs, '/', len(si))

if __name__ == '__main__':
    main()