import re, requests, json
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

print("robots/sitemap:")
for p in ["/robots.txt", "/sitemap.xml"]:
    r = requests.get(BASE + p, headers=UA, timeout=30)
    print(" ", p, r.status_code, r.headers.get("content-type"), "len", len(r.text), "head", r.text[:50].replace("\n", " "))

si = requests.get(BASE + "/search-index.json", headers=UA, timeout=60).json()["pages"]
paths = []
for p in si:
    s = p["slug"]
    path = "/" if s in ("index.html", "") else "/" + (s[:-5] if s.endswith(".html") else s)
    if path not in paths:
        paths.append(path)

def scan(path):
    h = requests.get(BASE + path, headers=UA, timeout=30).text
    hrefs = re.findall(r'href="([^"]+)"', h, re.I)
    rel = [x for x in hrefs if re.match(r'^(/?[A-Za-z0-9_\-]+\.html|/page\d)', x)]
    old = [x for x in hrefs if re.match(r'^https://[0-9a-f]{8}\.knox-demand\.pages\.dev/', x)]
    live = [x for x in hrefs if x.startswith("https://5cd66aa1.knox-demand.pages.dev/")]
    return {"path": path, "rel": len(rel), "old": len(old), "live": len(live), "hrefs": len(hrefs)}

res = []
with ThreadPoolExecutor(max_workers=20) as ex:
    futs = {ex.submit(scan, p): p for p in paths}
    for f in as_completed(futs):
        res.append(f.result())

print("\nSI pages:", len(res))
print("with relative links:", sum(1 for r in res if r["rel"]))
print("with old-host links:", sum(1 for r in res if r["old"]))
print("with live-host links:", sum(1 for r in res if r["live"]))
print("with no internal links at all (rel+old+live==0):", sum(1 for r in res if r["rel"] + r["old"] + r["live"] == 0))
print("old-host links total:", sum(r["old"] for r in res))
print("rel links total:", sum(r["rel"] for r in res))
print("live-host links total:", sum(r["live"] for r in res))
print("pages with old-host but no rel:", sum(1 for r in res if r["old"] and not r["rel"]))
print("\nold-host example:", [r["path"] for r in res if r["old"]][:3])