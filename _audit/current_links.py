import json, os, re, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://e70725fe.knox-demand.pages.dev'
INDEX = {p['slug'] for p in json.load(open('_audit/current_search-index.json'))['pages']}

def norm(href):
    if not href or href.startswith(('#', 'mailto:', 'tel:', 'javascript:')):
        return None
    if href.startswith('http'):
        path = urllib.parse.urlparse(href).path
    else:
        path = urllib.parse.urlparse(href).path
    if not path or path == '/':
        return 'index.html'
    if path.endswith('/'):
        path += 'index.html'
    return path.lstrip('/')

def check(slug):
    req = urllib.request.Request(BASE + '/' + slug, headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(req, timeout=25).read().decode('utf-8', 'ignore')
    links = set()
    for m in re.finditer(r'<a[^>]+href=["\']([^"\']+)["\']', html, re.I):
        n = norm(m.group(1))
        if n and (n.endswith('.html') or n == 'index.html'):
            links.add(n)
    return slug, links

with ThreadPoolExecutor(max_workers=8) as ex:
    graph = dict(ex.map(lambda s: check(s), sorted(INDEX)))

linked = set().union(*graph.values()) if graph else set()
print('indexed:', len(INDEX))
print('linked from somewhere:', len(INDEX & linked))
print('orphans:', len(INDEX - linked))
print('orphans:', sorted(INDEX - linked))
print('linked but not indexed:', sorted(linked - INDEX))
print('\noutlinks per page:')
for s in sorted(INDEX):
    print(f'  {s}: {len(graph[s])} -> {sorted(graph[s])}')