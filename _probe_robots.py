#!/usr/bin/env python3
import urllib.request

def head(url):
    try:
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.headers.get("content-type"), r.headers.get("x-robots-tag"), r.headers.get("cache-control")
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("content-type"), e.headers.get("x-robots-tag"), str(e.headers.get("content-length"))

for host in ["5cd66aa1", "e70725fe", "e139562f", "a2d8cfc8"]:
    base = f"https://{host}.knox-demand.pages.dev"
    print("=" * 60)
    print(base)
    for p in ["/", "/style.css", "/page01-afford"]:
        print("  ", p, head(base + p))

print("=" * 60)
print("custom domain guesses")
for d in ["knox-demand.pages.dev", "www.knox-demand.com"]:
    print(" ", d, head(f"https://{d}/"))
