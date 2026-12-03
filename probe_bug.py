import json, re, csv
from collections import Counter

d = json.load(open('search-index.json'))
pages = d.get('pages', d)
items = pages if isinstance(pages, list) else list(pages.values())
slugs = [p['slug'] for p in items]

rows = list(csv.DictReader(open('audit_results.csv')))
by_slug = {r['slug']: r for r in rows}

# Check schema URL bug: "https://https://" or "49ac77ed" domain
prob = []
for r in rows:
    s = r['schema'] or ''
    if 'https://https://' in s or '49ac77ed' in s:
        prob.append(r['slug'])
print('schema URL bug pages:', len(prob))
print(prob)

# how many have the domain bug at all
dom_bug = Counter()
for r in rows:
    s = r['schema'] or ''
    if 'https://https://' in s:
        dom_bug['double https'] += 1
    if '49ac77ed' in s:
        dom_bug['49ac77ed domain'] += 1
print('domain bug counts:', dict(dom_bug))

# Check canonical meta tag on a sample page
import urllib.request, ssl
ctx = ssl.create_default_context(); ctx.check_hostname=False; ctx.verify_mode=ssl.CERT_NONE
base='https://5cd66aa1.knox-demand.pages.dev'
def canon(slug):
    url = base + '/' + slug[:-5]
    try:
        req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        r = urllib.request.urlopen(req, timeout=15, context=ctx)
        html = r.read().decode('utf-8','replace')
        m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']*)["\']', html, re.I)
        return m.group(1) if m else None
    except Exception as e:
        return 'ERR '+str(e)

for s in ['index.html','page01-afford.html','page12-pests.html']:
    print(s, 'canonical:', canon(s))
