import json, re, urllib.request, urllib.error, concurrent.futures
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
INDEX = "knoxdemand/search-index.json"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return None, str(e)

with open(INDEX) as f:
    idx = json.load(f)["pages"]
slugs = [p.get("slug") for p in idx]

title_re = re.compile(r'<title>(.*?)</title>', re.S)
h1_re = re.compile(r'<h1[^>]*>(.*?)</h1>', re.S)

def check(slug):
    st, body = fetch(BASE + "/" + slug)
    t = title_re.search(body)
    h = h1_re.search(body)
    title = t.group(1).strip() if t else ""
    h1 = h.group(1).strip() if h else ""
    return (slug, title, h1, st)

with concurrent.futures.ThreadPoolExecutor(max_workers=30) as ex:
    futs = {ex.submit(check, s): s for s in slugs}
    results = []
    for f in concurrent.futures.as_completed(futs):
        results.append(f.result())

# Duplicate titles
titles = [r for r in results if r[1]]
dups = {t: [r[0] for r in results if r[1] == t] for t in set(r[1] for r in titles) if list(r[1] for r in titles).count(t) > 1}
dup_count = sum(1 for t in set(r[1] for r in titles) if list(r[1] for r in titles).count(t) > 1)
print("TOTAL_PAGES:", len(results))
print("DUPLICATE_TITLE_COUNT:", dup_count)
for t, pages in sorted(dups.items()):
    print("  TITLE:", repr(t))
    for p in pages:
        print("    ", p)

# Duplicate H1s
h1s = [r for r in results if r[2]]
dup_h1 = {h: [r[0] for r in results if r[2] == h] for h in set(r[2] for r in h1s) if list(r[2] for r in h1s).count(h) > 1}
dup_h1_count = sum(1 for h in set(r[2] for r in h1s) if list(r[2] for r in h1s).count(h) > 1)
print("DUPLICATE_H1_COUNT:", dup_h1_count)
for h, pages in sorted(dup_h1.items()):
    print("  H1:", repr(h), "->", pages[:5])

# HTTP status
non200 = [r for r in results if r[3] != 200]
print("NON_200:", len(non200), [r[0] for r in non200][:10])
