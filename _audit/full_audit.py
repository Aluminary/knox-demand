import json, os, re, collections
from concurrent.futures import ThreadPoolExecutor
import urllib.request, urllib.error

BASE = os.environ.get('AUDIT_BASE', 'https://5cd66aa1.knox-demand.pages.dev')
INDEX = os.environ.get('AUDIT_INDEX', 'search-index.json')
OUT = os.environ.get('AUDIT_OUT', '_audit/seo_audit_full.json')

def parse(html):
    def pat(rx, s, flags=re.S | re.I):
        m = re.search(rx, s, flags)
        return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''
    title = pat(r'<title[^>]*>(.*?)</title>', html)
    desc = pat(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html)
    if not desc:
        desc = pat(r'<meta[^>]+content=["\'](.*?)["\'][^>]*name=["\']description["\'](.*?)</meta>', html)
    h1 = re.sub(r'<[^>]+>', '', pat(r'<h1[^>]*>(.*?)</h1>', html))
    ld = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I)
    types, invalid, malformed_urls, article_fields, faq_q = [], [], [], [], 0
    for block in ld:
        try:
            obj = json.loads(block.strip())
        except Exception:
            invalid.append('json'); continue
        nodes = []
        if isinstance(obj, dict):
            nodes = [obj] + (obj.get('@graph') or []) if '@graph' in obj else [obj]
        elif isinstance(obj, list):
            nodes = obj
        for n in nodes:
            if not isinstance(n, dict):
                continue
            t = n.get('@type')
            if isinstance(t, list): types += t
            elif t: types.append(t)
            s = json.dumps(n)
            if 'https://https://' in s or 'pages.dev.pages.dev' in s:
                malformed_urls.append('url')
            if t == 'Article':
                article_fields.append({k: (k in n) for k in ['headline', 'image', 'datePublished', 'author', 'publisher', 'mainEntityOfPage']})
            if t == 'FAQPage':
                me = n.get('mainEntity') or []
                faq_q += len([q for q in me if isinstance(q, dict) and q.get('@type') == 'Question'])
                for q in me:
                    if isinstance(q, dict) and not (q.get('acceptedAnswer') or {}).get('text'):
                        malformed_urls.append('faq_missing_answer')
    og = {}
    for m in re.finditer(r'<meta[^>]+property=["\'](og:[^"\']+)["\'][^>]*content=["\'](.*?)["\']', html, re.S | re.I):
        og[m.group(1)] = m.group(2)
    return {
        'title': title, 'desc': desc, 'h1': h1,
        'schema_types': types, 'schema_blocks': len(ld),
        'invalid': len(invalid), 'malformed_schema': len(set(malformed_urls)),
        'article_fields': article_fields, 'faq_questions': faq_q, 'og': og,
    }

def check(slug):
    url = BASE + '/' + slug
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; SEO-audit/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            html = r.read().decode('utf-8', 'ignore')
            status = r.status
    except urllib.error.HTTPError as e:
        return {'slug': slug, 'status': e.code}
    except Exception as e:
        return {'slug': slug, 'status': 0, 'err': repr(e)}
    p = parse(html)
    p.update({'slug': slug, 'status': status, 'nbytes': len(html)})
    return p

slugs = [p['slug'] for p in json.load(open(INDEX))['pages']]
if 'index.html' not in slugs:
    slugs.insert(0, 'index.html')

results = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(check, slugs), 1):
        results.append(r)
        if i % 100 == 0:
            print('...', i, flush=True)

json.dump(results, open(OUT, 'w'), indent=1)
ok = [r for r in results if r.get('status') == 200]
print('total:', len(results), '200:', len(ok))
print('non-200:', [(r['slug'], r.get('status')) for r in results if r.get('status') != 200])
print('no title:', sum(1 for r in ok if not r.get('title')))
print('no desc:', sum(1 for r in ok if not r.get('desc')))
print('no h1:', sum(1 for r in ok if not r.get('h1')))
print('no schema:', sum(1 for r in ok if not r.get('schema_types')))
print('invalid jsonld:', sum(1 for r in ok if r.get('invalid')))
print('malformed schema url/faq:', sum(1 for r in ok if r.get('malformed_schema')))
print('schema combos:', collections.Counter(tuple(sorted(r['schema_types'])) for r in ok).most_common(10))
print('breadcrumb pages:', sum(1 for r in ok if 'BreadcrumbList' in r['schema_types']))
print('article field coverage:')
keys = ['headline', 'image', 'datePublished', 'author', 'publisher', 'mainEntityOfPage']
for k in keys:
    print(' ', k, sum(1 for r in ok if any(f[k] for f in r.get('article_fields', []))))
print('pages with 0 FAQ questions:', sum(1 for r in ok if 'FAQPage' in r['schema_types'] and r.get('faq_questions', 0) == 0))