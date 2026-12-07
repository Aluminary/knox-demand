import urllib.request, urllib.error, json

BASE = "https://5cd66aa1.knox-demand.pages.dev"
paths = ["/robots.txt", "/sitemap.xml", "/style.css", "/nonexistent-page-xyz.html", "/search-index.json"]
for p in paths:
    url = BASE + p
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read()
            print(p, r.status, r.headers.get("content-type"), len(b), r.headers.get("x-robots-tag"), repr(b[:80]))
    except urllib.error.HTTPError as e:
        print(p, e.code, e.headers.get("content-type"), len(e.read() or b""), e.headers.get("x-robots-tag"))
    except Exception as e:
        print(p, "ERR", repr(e)[:100])
