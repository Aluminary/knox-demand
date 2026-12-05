#!/usr/bin/env python3
import urllib.request, re

def get(base, path, timeout=20):
    url = base + path
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), dict(r.headers), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), dict(e.headers), e.read().decode("utf-8", "replace")

for base in ["https://knox-demand.pages.dev", "https://5cd66aa1.knox-demand.pages.dev"]:
    print("=" * 70)
    print(base)
    for p in ["/", "/page01-afford", "/page03-leaky-faucet", "/style.css", "/sitemap.xml", "/robots.txt"]:
        st, fin, h, body = get(base, p)
        t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
        title = re.sub(r"\s+", " ", t.group(1)).strip() if t else None
        print(f"{p:28} {st} len={len(body):6} robots={h.get('x-robots-tag')} ctype={h.get('Content-Type')}")
        print(f"    title={title!r}")
