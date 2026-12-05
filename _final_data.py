import json, os, re, collections, ssl, urllib.request

R = json.load(open('_audit_live_692.json'))
M = json.load(open('_audit_notidx_478.json'))
SI = json.load(open('search-index.json'))['pages']
BASE = 'https://5cd66aa1.knox-demand.pages.dev'

print('=== unique titles / duplicates ===')
c = collections.Counter(r['title'] for r in R)
print('pages', len(R), 'unique titles', len(c), 'duplicate groups', sum(1 for v in c.values() if v > 1))
print('pages in duplicate groups', sum(v for v in c.values() if v > 1))
print('top groups:')
for t, n in c.most_common(15):
    if n > 1:
        ex = [r['slug'] for r in R if r['title'] == t][:3]
        print(f'  {n:3d}x  {t}  e.g. {ex}')

print('\n=== title lengths ===')
print(' <30:', sum(1 for r in R if len(r['title']) < 30))
print('30-39:', sum(1 for r in R if 30 <= len(r['title']) <= 39))
print('40-49:', sum(1 for r in R if 40 <= len(r['title']) <= 49))
print('50-60:', sum(1 for r in R if 50 <= len(r['title']) <= 60))
print('>60:', sum(1 for r in R if len(r['title']) > 60))
print('50-61 pages:', [(r['slug'], len(r['title']), r['title']) for r in R if len(r['title']) >= 50])

print('\n=== meta ===')
print('missing', sum(1 for r in R if not r['meta']))
print('present', sum(1 for r in R if r['meta']))
print('len min/max', min(len(r['meta']) for r in R if r['meta']), max(len(r['meta']) for r in R if r['meta']))

print('\n=== schema ===')
print('Article', sum(1 for r in R if 'Article' in r['ld_types']))
print('FAQPage', sum(1 for r in R if 'FAQPage' in r['ld_types']))
print('Organization', sum(1 for r in R if 'Organization' in r['ld_types']))
print('BreadcrumbList', sum(1 for r in R if 'BreadcrumbList' in r['ld_types']))
print('ld_blocks dist', collections.Counter(r['ld_blocks'] for r in R))
print('ld invalid', sum(r['ld_invalid'] for r in R))

print('\n=== search index ===')
print('entries', len(SI), 'unique slugs', len(set(p['slug'] for p in SI)))
print('empty desc', sum(1 for p in SI if not p.get('description')))
print('nonempty desc', sum(1 for p in SI if p.get('description')))
print('empty keywords', sum(1 for p in SI if not p.get('keywords')))
print('empty body_keywords', sum(1 for p in SI if not p.get('body_keywords')))

print('\n=== 475 breakdown ===')
print('total', len(M))
print('pageNNN', sum(1 for r in M if re.match(r'^page\d{3}[_-]', r['slug'])))
print('2-digit', sum(1 for r in M if re.match(r'^page\d{2}[_-]', r['slug'])))
print('other', [r['slug'] for r in M if not re.match(r'^page\d{2}[_-]', r['slug'])])
print('all fallback', all(r['fallback'] for r in M), 'all 200', all(r['status'] == 200 for r in M))

print('\n=== linked pages / orphans ===')
G = json.load(open('_link_graph.json'))
print('orphans', len(G['orphans']), 'of', len(R))
print('targets', len(G['targets']), 'not in index', len(G['missing_targets']))
print('top indegree', sorted(G['indeg'].items(), key=lambda x: -x[1])[:10])

print('\n=== sitemap/robots live ===')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()
for path in ['sitemap.xml', 'robots.txt', 'nonexistent-page-xyz.html']:
    req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=20, context=CTX) as resp:
        body = resp.read()
        txt = body.decode('utf-8', 'replace')
        print(path, resp.status, resp.headers.get('content-type'), len(body), 'doctype=', txt.lower().lstrip().startswith('<!doctype html'), 'locs=', txt.count('<loc>'))

print('\n=== canonical/robots meta counts ===')
import concurrent.futures
def check(slug):
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            t = r.read().decode('utf-8', 'replace')
        return (('canonical' if 'rel="canonical"' in t or "rel='canonical'" in t else ''),
                ('metarobots' if 'name="robots"' in t or "name='robots'" in t else ''))
    except Exception:
        return ('ERR', 'ERR')
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    res = list(ex.map(check, [p['slug'] for p in SI]))
print('with canonical', sum(1 for a, b in res if a), 'with robots meta', sum(1 for a, b in res if b))