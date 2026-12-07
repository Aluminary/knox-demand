import json, os, re
from collections import Counter, defaultdict
from urllib.parse import urlparse, urljoin, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://5cd66aa1.knox-demand.pages.dev'
rows = [json.loads(l) for l in open(os.path.join(HERE, 'live_results.jsonl'), encoding='utf-8') if l.strip()]
idx_slugs = [p['slug'] for p in json.load(open(os.path.join(HERE, 'live_si.json'), encoding='utf-8'))['pages']]
idx_norm = {s[:-5] if s.lower().endswith('.html') else s for s in idx_slugs}


def norm(href):
    if not href:
        return None
    if href.startswith(('mailto:', 'tel:', 'javascript:', 'data:')):
        return None
    u = urlparse(urljoin(BASE, href))
    if u.netloc not in ('5cd66aa1.knox-demand.pages.dev', 'www.5cd66aa1.knox-demand.pages.dev'):
        return None
    path = u.path.rstrip('/') or '/'
    if path.endswith('.html'):
        path = path[:-5]
    return path


discovered = Counter()
src_links = defaultdict(set)
assets = set()
for r in rows:
    for href, text in (r.get('links') or []):
        n = norm(href)
        if not n:
            continue
        if n.startswith('/style.css') or n.startswith('/favicon') or n in ('/robots.txt', '/sitemap.xml'):
            assets.add(n)
            continue
        discovered[n] += 1
        src_links[r['slug']].add(n)

print('index pages:', len(idx_slugs), 'normalized:', len(idx_norm))
print('discovered internal paths:', len(discovered))
print('discovered not in index:', len(set(discovered) - idx_norm))
for n in sorted(set(discovered) - idx_norm)[:50]:
    print('  NOT-INDEXED LINK:', n, 'from', sum(1 for r in rows if n in src_links[r['slug']]))
print('index not discovered (orphans):', len(idx_norm - set(discovered)))
print('\ntop linked paths:')
for n, c in discovered.most_common(25):
    print(f'  {c:3d}  {n}')
print('\nassets:', sorted(assets)[:20])
print('\nhomepage links:')
home = next(r for r in rows if r['slug'] == 'index.html')
print('  count:', len(home.get('links') or []))
for href, text in (home.get('links') or [])[:40]:
    print('   ', href, '->', text[:60])
print('\npage01 links:')
p1 = next(r for r in rows if r['slug'] == 'page01-afford.html')
print('  count:', len(p1.get('links') or []))
for href, text in (p1.get('links') or [])[:40]:
    print('   ', href, '->', text[:60])