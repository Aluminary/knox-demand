#!/usr/bin/env python3
import json
import os
import re
import urllib.error
import urllib.request
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = "content"

def get(path, timeout=30):
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 SEOAudit"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:
        return "ERR", str(e).encode()

# repo sitemap
with open(os.path.join(ROOT, "sitemap.xml"), "rb") as f:
    sm = f.read().decode("utf-8", "replace")
sm_urls = re.findall(r"<loc>(.*?)</loc>", sm)
print("repo sitemap urls:", len(sm_urls))
print("sample:", sm_urls[:3])

# repo html files
html_files = [f for f in os.listdir(ROOT) if f.endswith(".html")]
print("repo html files:", len(html_files))

# search index
idx = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
pages = idx.get("pages", idx) if isinstance(idx, dict) else idx
print("index pages:", len(pages))
print("index sample keys:", list(pages[0].keys()))

si_slugs = {p["slug"] for p in pages}
html_set = set(html_files)
print("html not in index:", len(html_set - si_slugs))
print(sorted(html_set - si_slugs)[:30])
print("index not in html:", len(si_slugs - html_set))
print(sorted(si_slugs - html_set)[:30])

sm_slugs = set()
for u in sm_urls:
    sm_slugs.add(u.rstrip("/").split("/")[-1])
print("sitemap slugs:", len(sm_slugs))
print("sitemap not in html:", len(sm_slugs - html_set))
print(sorted(sm_slugs - html_set)[:30])
print("html not in sitemap:", len(html_set - sm_slugs))
print(sorted(html_set - sm_slugs)[:30])

for p in ["/sitemap.xml", "/search-index.json", "/robots.txt", "/page01-afford.html",
          "/page705.html", "/page05-unclog-sink.html", "/page700.html", "/does-not-exist.html"]:
    st, body = get(p)
    print(f"{p}: {st} {len(body)}")