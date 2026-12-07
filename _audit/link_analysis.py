import json, re, collections, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import urllib.error

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
INDEX = {p['slug'] for p in json.load(open('search-index.json'))['pages']}

def norm(href, base_slug):
    if not href or href.startswith(('mailto:', 'tel:', 'javascript:', '#')):
        return None
    if href.startswith('http'):
        u = urllib.parse.urlparse(href)
        if u.netloc != '5cd66aa1.knox-demand.pages.dev':
            return None
        path = u.path
    else:
        path = urllib.parse.urlparse(href).path
    if not path or path == '/':
        return 'index.html'
    if path.endswith('/'):
        path = path + 'index.html'
    if path.startswith('/'):
        path = path.lstrip('/')
    return path

def check(slug):
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0 (compatible; link-audit/1.0)'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            html = r.read().decode('utf-8', 'ignore')
    except Exception as e:
        return slug, set(), repr(e)
    links = set()
    for m in re.finditer(r'<a[^>]+href=["\']([^"\']+)["\']', html, re.I):
        n = norm(m.group(1), slug)
        if n and n.endswith('.html') or (n and n == 'index.html'):
            links.add(n)
    return slug, links, None

slugs = sorted(INDEX)
graph = {}
errors = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, (slug, links, err) in enumerate(ex.map(check, slugs), 1):
        if err:
            errors.append((slug, err))
        graph[slug] = links
        if i % 100 == 0:
            print('...', i, flush=True)

linked_any = set().union(*graph.values()) if graph else set()
print('pages:', len(slugs))
print('linked targets not in index:', len(linked_any - INDEX))
print(sorted(linked_any - INDEX)[:30])
print('index pages never linked from any page:', len(INDEX - linked_any))
print(sorted(INDEX - linked_any)[:30])
print('fetch errors:', errors[:5], 'count', len(errors))
json.dump({k: sorted(v) for k, v in graph.items()}, open('_audit/link_graph.json', 'w'), indent=1)