#!/usr/bin/env python3
import urllib.request, re, xml.etree.ElementTree as ET
from collections import Counter

BASE = "https://knox-demand.pages.dev"

def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", "replace")

print("=== robots.txt ===")
st, h, body = get("/robots.txt")
print(st, h.get("content-type"), len(body))
print(body[:1200])

print("\n=== sitemap.xml ===")
st, h, body = get("/sitemap.xml")
print(st, h.get("content-type"), len(body))
print("head:", body[:500])
urls = re.findall(r"<loc>(.*?)</loc>", body)
print("loc count:", len(urls))
print("first:", urls[:5])
print("last:", urls[-5:])
print("has .html:", sum(1 for u in urls if u.endswith(".html")))

print("\n=== page01 / page03 on default ===")
for p in ["/page01-afford", "/page03-leaky-faucet", "/page04-hvac-filter"]:
    st, h, body = get(p)
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    d = re.search(r'<meta\s+name=["\']description["\'][^>]*content=["\'](.*?)["\']', body, re.S | re.I)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    can = re.findall(r'<link[^>]*rel=["\']canonical["\'][^>]*>', body)
    ld = re.findall(r"application/ld\+json", body)
    print(f"\n{p} {st} len={len(body)}")
    print(" title:", re.sub(r"\s+", " ", t.group(1)).strip() if t else None)
    print(" desc:", (d.group(1)[:120] + "...") if d and len(d.group(1)) > 120 else (d.group(1) if d else None))
    print(" h1:", [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip() for x in h1])
    print(" canonical:", can[:1])
    print(" ld blocks:", ld)
