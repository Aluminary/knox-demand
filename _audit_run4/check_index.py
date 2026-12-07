import urllib.request, json, re
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()

st, b = get("/search-index.json")
si = json.loads(b)
pages = si["pages"] if isinstance(si, dict) and "pages" in si else si
print("index entries:", len(pages))
print("sample slugs:", [p.get("slug") for p in pages[:8]])
print("last slugs:", [p.get("slug") for p in pages[-5:]])
titles = {p.get("slug"): p.get("title") for p in pages}

def check(slug):
    url = BASE + "/" + slug
    try:
        st, body = get(url, 20)
        txt = body[:4000].decode("utf-8", "replace")
        title = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
        title = title.group(1).strip() if title else ""
        return slug, st, len(body), title[:90]
    except Exception as e:
        return slug, "ERR", 0, str(e)[:80]

slugs = [p.get("slug") for p in pages]
with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(check, slugs))

from collections import Counter
print("status:", Counter(r[1] for r in res))
home = [r for r in res if r[2] and r[2] > 7000 and len(r[3]) > 0]
print("suspicious homepage-sized:", len([r for r in res if r[2] == 7188]))
for r in res[:12]:
    print(r)
print("...")
for r in res[-5:]:
    print(r)