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

# index slugs
with open('search-index.json', encoding='utf-8', errors='replace') as f:
    idx = json.load(f)
idx_slugs = set(p['slug'].replace('.html','') for p in idx['pages'])
print("index slugs:", len(idx_slugs))

# crawl from homepage
start = BASE + "/"
tocrawl = deque([start])
seen_urls = set()
found_slugs = set()
http200 = 0
nonindex = []
limit = 300
while tocrawl and len(found_slugs) < limit:
    url = tocrawl.popleft()
    if url in seen_urls:
        continue
    seen_urls.add(url)
    status, html = fetch(url)
    if status == 200 and isinstance(html, bytes):
        try:
            text = html.decode('utf-8', errors='replace')
        except Exception:
            continue
        # canonical / href
        for m in re.finditer(r'<a[^>]+href=["\']([^"\']+)["\']', text, re.I):
            href = m.group(1).strip()
            if not href or href.startswith(('#','mailto:','tel:','javascript:')):
                continue
            u = href if href.startswith('http') else BASE + href
            if u in seen_urls:
                continue
            # only crawl same domain
            if not u.startswith(BASE):
                continue
            tocrawl.append(u)
            # extract slug from path
            path = u[len(BASE):].rstrip('/')
            if path:
                slug = path.rsplit('?',1)[0].rstrip('/')
                found_slugs.add(slug)
        # count 200
        http200 += 1
    else:
        # non-200 page URL
        path = url[len(BASE):].rstrip('/')
        if path and path not in ('', 'robots.txt'):
            slug = path.rsplit('?',1)[0].rstrip('/')
            if slug:
                nonindex.append((url, status, slug))
                # if slug not in index and url not already counted
                if slug not in idx_slugs:
                    nonindex.append((url, status, slug))

print("http 200 fetched:", http200)
print("unique slugs discovered from crawl:", len(found_slugs))
print("slugs in crawl NOT in index:", sorted(found_slugs - idx_slugs))
print("live urls NOT in index (status):", nonindex[:40])
