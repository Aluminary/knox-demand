import urllib.request, json, sys, os

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.headers.get("content-type"), r.read()

for p in ["/sitemap.xml", "/search-index.json", "/robots.txt"]:
    try:
        st, ct, b = get(p)
        print(p, st, len(b), ct)
        print(b[:400].decode("utf-8", "replace").replace("\r", " ").replace("\n", " "))
        print("---")
    except Exception as e:
        print(p, "ERR", type(e).__name__, e)
        print("---")