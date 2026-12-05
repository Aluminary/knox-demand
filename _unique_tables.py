import json, re, collections
R = json.load(open('_audit_live_692.json'))
G = json.load(open('_link_graph.json'))
indeg = G['indeg']
c = collections.Counter(r['title'] for r in R)
dup = {t: n for t, n in c.items() if n > 1}

def kind(slug):
    if slug == 'index.html': return 'index'
    if re.match(r'^page\d{2}-', slug): return '2digit'
    if re.match(r'^page\d{3}_', slug): return '3digit'
    return 'other'

print('=== 22 UNIQUE PAGES ===')
for r in sorted(R, key=lambda x: (x['slug'] != 'index.html', x['slug'])):
    if kind(r['slug']) in ('index', '2digit') and r['title'] not in dup:
        meta = r['meta'] if r['meta'] else '— MISSING'
        print('|', r['slug'], '| 200 |', r['title'], '|', r['h1'], '|', meta[:120], '|', '+'.join(r['ld_types']), '|', 'OK' if r['meta'] else 'FLAG missing meta', '| indeg', indeg.get(r['slug'], 0), '|')

print('\n=== 53 DUPLICATE GROUPS (all 670 pages) ===')
for t, n in sorted(dup.items(), key=lambda x: -x[1]):
    ex = [r['slug'] for r in R if r['title'] == t][:4]
    schemas = set(tuple(r['ld_types']) for r in R if r['title'] == t)
    metas = all(r['meta'] for r in R if r['title'] == t)
    print(f'{n}\t{t}\t{"+".join(next(iter(schemas)))}\tmeta={"Y" if metas else "N"}\t{ex}')

print('\n=== 3 CORE MISSING PAGES ===')
M = json.load(open('_audit_notidx_478.json'))
for slug in ['about.html', 'glossary.html', 'home.html']:
    r = next((x for x in M if x['slug'] == slug), None)
    print(slug, r)
print('pageNNN', sum(1 for r in M if re.match(r'^page\d{3}[_-]', r['slug'])))
print('2digit', sum(1 for r in M if re.match(r'^page\d{2}[_-]', r['slug'])))