import json, re, ssl, urllib.request, csv, collections, os

R = json.load(open('_audit_live_692.json'))
M = json.load(open('_audit_notidx_478.json'))
G = json.load(open('_link_graph.json'))
indeg = G['indeg']
SI = json.load(open('search-index.json'))['pages']
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'
CTX = ssl.create_default_context()

def get(path):
    req = urllib.request.Request(BASE + '/' + path, headers={'User-Agent': UA})
    try:
        with urllib.request.urlopen(req, timeout=20, context=CTX) as r:
            return r.status, r.headers.get('content-type'), r.read()
    except Exception as e:
        return 'ERR', str(e), b''

def meta_of(txt):
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', txt, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

def title_of(txt):
    m = re.search(r'<title[^>]*>(.*?)</title>', txt, re.S | re.I)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''

def h1_of(txt):
    m = re.findall(r'<h1[^>]*>(.*?)</h1>', txt, re.S | re.I)
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', m[0])).strip() if m else ''

def schema_types(txt):
    types = []
    for b in re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', txt, re.S | re.I):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict) and o.get('@type'):
                types.append(o['@type'] if isinstance(o['@type'], str) else '+'.join(o['@type']))
        except Exception:
            pass
    return '+'.join(types) if types else 'none'

# duplicate counts
c = collections.Counter(r['title'] for r in R)
dup = {t: n for t, n in c.items() if n > 1}

rows = []
for r in sorted(R, key=lambda x: (x['slug'] != 'index.html', x['slug'])):
    status = 'OK'
    notes = []
    if not r['meta']:
        status = 'FLAG: missing meta'
        notes.append('no meta description')
    if r['title'] in dup:
        status = f'FLAG: duplicate title ({dup[r["title"]]}x)'
        notes.append(f'shares title/H1 with {dup[r["title"]]-1} other pages')
    if indeg.get(r['slug'], 0) == 0:
        notes.append('orphan (0 internal inbound links)')
    if len(r['title']) < 50:
        notes.append(f'title {len(r["title"])} chars (<50)')
    rows.append([r['slug'], '200', r['title'], r['h1'], r['meta'] or '— MISSING', '+'.join(r['ld_types']), status, '; '.join(notes)])

# 475 missing
for x in sorted(M, key=lambda y: y['slug']):
    rows.append([x['slug'], '200 (fallback)', x['title'], 'Every Homeowner Question, Answered — in Plain English.',
                 'Knox Demand answers every homeowner question — buying, maintenance, plumbing, HVAC, roofing, and more. Practical guides for Knoxville and beyond.',
                 'Organization + Article (homepage)', 'SOFT 404 — not deployed/indexed',
                 'not in search-index.json; live returns 7,188-byte homepage HTML'])

# search.html
code, ct, body = get('search.html')
txt = body.decode('utf-8', 'replace')
rows.append(['search.html', str(code), title_of(txt), '— none (live)', meta_of(txt) or '— MISSING', schema_types(txt) or 'none',
             'NOT IN SEARCH-INDEX', 'utility page; live has 0 H1; SearchPage URL malformed (double https)'])

# sitemap / robots
for slug in ['sitemap.xml', 'robots.txt']:
    code, ct, body = get(slug)
    txt = body.decode('utf-8', 'replace')
    rows.append([slug, str(code), title_of(txt), h1_of(txt), meta_of(txt) or '— MISSING', schema_types(txt) or 'none',
                 'BROKEN — HTML, 0 URLs', f'served {ct}; no <loc> entries; not a sitemap/robots file'])

out = '_seo_audit_2026-12-04_full.csv'
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Page', 'HTTP', 'Title', 'H1', 'Meta', 'Schema', 'Status', 'Notes'])
    w.writerows(rows)

print('rows', len(rows))
print('indexed', len(R), 'missing', len(M), 'extra', len(rows) - len(R) - len(M))
print('status counts:')
for k, v in collections.Counter(r[6].split(' —')[0].split(' (')[0] for r in rows).most_common():
    print(' ', v, k)
print('wrote', out, os.path.getsize(out))