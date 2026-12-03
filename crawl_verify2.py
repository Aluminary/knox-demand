import json, re, urllib.request, urllib.error
from collections import deque

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read() if e.fp else b""
    except Exception as e:
        return None, str(e).encode()

with open('search-index.json', encoding='utf-8', errors='replace') as f:
    idx = json.load(f)
idx_slugs = set(p['slug'].replace('.html','') for p in idx['pages'])

tocrawl = deque([BASE + "/"])
seen = set(); found = set(); nonindex = []; http200 = 0
capped = 0
while tocrawl and capped < 400:
    url = tocrawl.popleft()
    if url in seen: continue
    seen.add(url)
    status, html = fetch(url)
    if status == 200 and isinstance(html, bytes):
        try: text = html.decode('utf-8','replace')
        except Exception: continue
        for m in re.finditer(r'<a[^>]+href=["\']([^"\']+)["\']', text, re.I):
            href = m.group(1).strip()
            if not href or href.startswith(('#','mailto:','tel:','javascript:')): continue
            u = href if href.startswith('http') else BASE + '/' + href.lstrip('/')
            if u in seen or not u.startswith(BASE): continue
            tocrawl.append(u)
            path = u[len(BASE):].rstrip('/').split('?')[0]
            if path:
                slug = path.rstrip('/')
                found.add(slug)
        http200 += 1
    else:
        path = url[len(BASE):].rstrip('/').split('?')[0]
        if path and path not in ('', 'robots.txt'):
            slug = path.rstrip('/')
            if slug and slug not in idx_slugs:
                nonindex.append((url, status, slug))
                capped += 1
print("http200 fetched:", http200, "unique urls seen:", len(seen))
print("unique slugs discovered:", len(found))
print("discovered NOT in index:", sorted(f for f in found if f not in idx_slugs))
print("index slugs not discovered (may not be link-reachable):", sorted(idx_slugs - found)[:10])
print("live non-200 or unindexed urls:", nonindex[:20], "count=", len(nonindex))
