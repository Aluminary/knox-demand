#!/usr/bin/env python3
"""Probe live Knox Demand site: sitemap, search-index, and page health."""
import json
import re
import urllib.error
import urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"


def get(path, timeout=30):
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 SEOAudit"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:
        return "ERR", str(e).encode()


st, site = get("/sitemap.xml")
print("sitemap:", st, len(site))
if st == 200:
    urls = re.findall(rb"<loc>(.*?)</loc>", site)
    print("sitemap urls:", len(urls), "unique:", len(set(u.decode() for u in urls)))
    print("first:", urls[0][:120] if urls else None)

st, idx = get("/search-index.json")
print("search-index:", st, len(idx))
try:
    d = json.loads(idx)
    pages = d.get("pages", d) if isinstance(d, dict) else d
    print("index entries:", len(pages))
    slugs = [p.get("slug") for p in pages] if isinstance(pages, list) else []
    print("unique slugs:", len(set(slugs)))
    print("sample:", slugs[:8])
except Exception as e:
    print("parse err:", e)