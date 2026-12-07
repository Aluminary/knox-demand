import json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
import urllib.request, urllib.parse, urllib.error

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
OUT = '_audit/audit_results.json'

d = json.load(open('search-index.json'))
slugs = [p['slug'] for p in d['pages']]
if 'index.html' not in slugs:
    slugs.insert(0, 'index.html')

def parse(html):
    def pat(rx, s, flags=re.S|re.I):
        m = re.search(rx, s, flags)
        return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''
    title = pat(r'<title[^>]*>(.*?)</title>', html)
    desc = pat(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html)
    if not desc:
        desc = pat(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\']', html)
    h1 = pat(r'<h1[^>]*>(.*?)</h1>', html)
    h1 = re.sub(r'<[^>]+>', '', h1)
    # json-ld
    ld = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S|re.I)
    types = []
    for block in ld:
        try:
            obj = json.loads(block.strip())
        except Exception:
            types.append('INVALID_JSON')
            continue
        if isinstance(obj, dict):
            t = obj.get('@type')
            if isinstance(t, list): types += t
            elif t: types.append(t)
            if '@graph' in obj:
                for n in obj['@graph']:
                    if isinstance(n, dict) and n.get('@type'): types.append(n['@type'])
        elif isinstance(obj, list):
            for n in obj:
                if isinstance(n, dict) and n.get('@type'): types.append(n['@type'])
    og = {}
    for m in re.finditer(r'<meta[^>]+property=["\'](og:[^"\']+)["\'][^>]*content=["\'](.*?)["\']', html, re.S|re.I):
        og[m.group(1)] = m.group(2)
    return {
        'title': title, 'desc': desc, 'h1': h1,
        'schema_types': types, 'schema_blocks': len(ld),
        'og': og, 'n_jsonld_blocks': len(ld),
    }

def check(slug):
    url = BASE + '/' + slug
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; SEO-audit/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            html = r.read().decode('utf-8', 'ignore')
            status = r.status
            final = r.geturl()
    except urllib.error.HTTPError as e:
        return {'slug': slug, 'status': e.code, 'err': str(e)}
    except Exception as e:
        return {'slug': slug, 'status': 0, 'err': repr(e)}
    p = parse(html)
    p.update({'slug': slug, 'url': final if final != url else url, 'status': status, 'nbytes': len(html)})
    return p

results = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(check, slugs), 1):
        results.append(r)
        if i % 100 == 0:
            print('...', i, flush=True)

with open(OUT, 'w') as f:
    json.dump(results, f, indent=1)

ok = [r for r in results if r.get('status') == 200]
print('total:', len(results), '200:', len(ok))
print('non-200:', [(r['slug'], r.get('status'), r.get('err')) for r in results if r.get('status') != 200][:40])
print('no title:', sum(1 for r in ok if not r.get('title')))
print('no desc:', sum(1 for r in ok if not r.get('desc')))
print('no h1:', sum(1 for r in ok if not r.get('h1')))
print('no schema:', sum(1 for r in ok if not r.get('schema_types')))
print('invalid jsonld:', sum(1 for r in ok if 'INVALID_JSON' in r.get('schema_types', [])))