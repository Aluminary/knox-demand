import json, re, hashlib
from collections import Counter

D = json.load(open('_audit_2026-12-04_1400.json', encoding='utf-8'))
rows = list(D.values())

print('SCHEMA TYPE COUNTS:')
c = Counter()
for r in rows:
    types = tuple(r.get('schema_types') or [])
    c[types] += 1
for k, v in c.most_common():
    print(v, k)

print('\nFAQPage-only pages:')
for r in sorted(rows, key=lambda x: str(x['page'])):
    if r.get('schema_types') == ['FAQPage']:
        print(' ', r['page'], r.get('meta_status'), r.get('issues'))

print('\nBAD HOST CHECK (fetch a few):')
import requests
for p in ['page06-electrical.html', 'page19-bed-bug-bites.html', 'search.html', 'page18-winterize.html']:
    r = requests.get('https://5cd66aa1.knox-demand.pages.dev/' + p, headers={'User-Agent':'Mozilla/5.0'}, timeout=20)
    txt = r.text
    m = re.search(r'https://https://[^\s"\\]+', txt)
    print(p, '->', m.group(0)[:200] if m else 'none')

print('\nSEARCH INDEX:')
si = json.load(open('search-index.json', encoding='utf-8'))['pages']
print('local entries', len(si), 'unique', len({p['slug'] for p in si}))
print('nonempty desc', sum(1 for p in si if p.get('description')))
print('live si size', len(requests.get('https://5cd66aa1.knox-demand.pages.dev/search-index.json', timeout=20).text))
print('local si size', len(open('search-index.json', encoding='utf-8').read()))
print('local sha', hashlib.sha256(open('search-index.json','rb').read()).hexdigest()[:16])

print('\nHTTP HEADERS sample:')
r = requests.get('https://5cd66aa1.knox-demand.pages.dev/page01-afford.html', headers={'User-Agent':'Mozilla/5.0'}, timeout=20, allow_redirects=False)
print(r.status_code, dict(r.headers))
r2 = requests.get('https://5cd66aa1.knox-demand.pages.dev/nonexistent-xyz.html', headers={'User-Agent':'Mozilla/5.0'}, timeout=20, allow_redirects=True)
print('nonexistent:', r2.status_code, len(r2.text), (re.search(r'<title>(.*?)</title>', r2.text, re.S).group(1) if re.search(r'<title>(.*?)</title>', r2.text, re.S) else '')[:80])