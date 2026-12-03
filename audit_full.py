import json, re, ssl, csv, time, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
d = json.load(open('search-index.json'))
pages = d.get('pages', d)
items = pages if isinstance(pages, list) else list(pages.values())
slugs = [p['slug'] for p in items]

def fetch(slug):
    url = BASE + '/' + slug[:-5]  # strip .html
    row = {'slug': slug, 'url': url, 'http': None, 'title': None, 'h1': None,
           'meta_desc': None, 'schema': None, 'schema_count': None, 'error': None}
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64)'})
        r = urllib.request.urlopen(req, timeout=20, context=ctx)
        row['http'] = r.status
        html = r.read().decode('utf-8', errors='replace')
        # title
        m = re.search(r'<title>(.*?)</title>', html, re.S)
        row['title'] = re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else None
        # h1
        m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S)
        row['h1'] = re.sub(r'<[^>]+>', '', m.group(1)).strip() if m else None
        # meta description
        m = re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)["\']', html, re.I)
        row['meta_desc'] = m.group(1).strip() if m else None
        # JSON-LD
        ld_blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S)
        row['schema_count'] = len(ld_blocks)
        if ld_blocks:
            row['schema'] = ld_blocks[0][:400]
    except Exception as e:
        row['error'] = str(e)
        row['http'] = None
    return row

results = []
t0 = time.time()
with ThreadPoolExecutor(max_workers=16) as ex:
    futs = {ex.submit(fetch, s): s for s in slugs}
    for i, f in enumerate(as_completed(futs)):
        results.append(f.result())
        if (i + 1) % 100 == 0:
            print('done', i + 1, 'of', len(slugs), 'elapsed', round(time.time() - t0, 1))
print('done', len(results), 'elapsed', round(time.time() - t0, 1))

# Summary
http_counts = {}
for r in results:
    http_counts[r['http']] = http_counts.get(r['http'], 0) + 1
print('HTTP distribution:', http_counts)
missing = [r for r in results if r['http'] != 200 or r['http'] is None]
print('non-200 count:', len(missing))
for r in missing[:20]:
    print('  MISSING', r['slug'], r['http'], r['error'])

# schema validity
bad_schema = []
for r in results:
    if r['schema_count'] == 0:
        bad_schema.append(r['slug'])
print('no schema count:', len(bad_schema))
print('first 20 no-schema:', bad_schema[:20])

# meta description missing
no_meta = [r['slug'] for r in results if not r['meta_desc']]
print('no meta desc:', len(no_meta), no_meta[:10])

with open('audit_results.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['slug', 'url', 'http', 'title', 'h1', 'meta_desc', 'schema', 'schema_count', 'error'])
    w.writeheader()
    w.writerows(results)
print('wrote audit_results.csv')
