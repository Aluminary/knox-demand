import re, os, requests
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}
si = requests.get(BASE + "/search-index.json", headers=UA, timeout=60).json()["pages"]
paths = []
for p in si:
    slug = p["slug"]
    path = "/" if slug in ("index.html", "") else "/" + (slug[:-5] if slug.endswith(".html") else slug)
    if path not in paths:
        paths.append(path)

def scan(path):
    try:
        r = requests.get(BASE + path, headers=UA, timeout=30)
        h = r.text
    except Exception as e:
        return {"path": path, "err": str(e)[:50]}
    hrefs = re.findall(r'href="([^"]+)"', h, re.I)
    rel = [x for x in hrefs if re.match(r'^(/?[A-Za-z0-9_\-]+\.html|/page\d)', x)]
    live_abs = [x for x in hrefs if x.startswith("https://5cd66aa1.knox-demand.pages.dev/")]
    old_abs = [x for x in hrefs if re.match(r'^https://[0-9a-f]{8}\.knox-demand\.pages\.dev/', x)]
    hashes = {re.match(r'^https://([0-9a-f]{8})\.', x).group(1) for x in old_abs}
    return {"path": path, "hrefs": len(hrefs), "rel": len(rel), "live_abs": len(live_abs),
            "old_abs": len(old_abs), "old_hosts": sorted(hashes), "hashes": sorted(hashes)}

res = []
with ThreadPoolExecutor(max_workers=20) as ex:
    futs = {ex.submit(scan, p): p for p in paths}
    for f in as_completed(futs):
        res.append(f.result())

print("pages", len(res))
print("pages with 0 hrefs:", sum(1 for r in res if r.get("hrefs", 0) == 0))
print("pages with 0 internal (rel+live) links:", sum(1 for r in res if r.get("rel", 0) + r.get("live_abs", 0) == 0))
print("pages with old-host links:", sum(1 for r in res if r.get("old_abs", 0) > 0))
print("old hosts seen:", sorted({h for r in res for h in r.get("old_hosts", [])}))
print("total rel links:", sum(r.get("rel", 0) for r in res))
print("total live-abs links:", sum(r.get("live_abs", 0) for r in res))
print("total old-abs links:", sum(r.get("old_abs", 0) for r in res))
print("\nsample pages with links:")
for r in res:
    if r.get("rel", 0) or r.get("live_abs", 0) or r.get("old_abs", 0):
        print(" ", r["path"], "rel", r.get("rel"), "live", r.get("live_abs"), "old", r.get("old_abs"), r.get("old_hosts"))

print("\n--- robots.txt / sitemap.xml content-type ---")
for p in ["/robots.txt", "/sitemap.xml"]:
    r = requests.get(BASE + p, headers=UA, timeout=30)
    print(p, r.status_code, r.headers.get("content-type"), "len", len(r.text), "starts", r.text[:60].replace("\n", " "))