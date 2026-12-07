#!/usr/bin/env python3
import json, os, re
from concurrent.futures import ThreadPoolExecutor
import urllib.request, urllib.error

BASE = "https://5cd66aa1.knox-demand.pages.dev/"
ROOT = r"C:\Users\Nathans first comput\knox"
UA = {"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"}


def get(path):
    try:
        req = urllib.request.Request(BASE + path, headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.getcode(), r.read().decode("utf-8", "replace"), r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        return e.code, "", e.headers.get("Content-Type", "")
    except Exception as e:
        return None, "", str(e)


idx = json.load(open(os.path.join(ROOT, "content", "search-index.json"), encoding="utf-8"))
slugs = [p["slug"] for p in idx["pages"]]
canon = [re.sub(r"\.html$", "", s) for s in slugs]


def work(c):
    st, body, ct = get(c)
    noindex = "noindex" in body.lower()
    canonical = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', body, re.I)
    canon_url = canonical.group(0) if canonical else ""
    return c, st, ct, noindex, canon_url[:200]


with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(work, canon))

print("noindex pages:", [r[0] for r in res if r[3]])
print("content types:", {r[2] for r in res})
print("no canonical:", sum(1 for r in res if "rel=" not in r[4].lower()))
print("sample canonicals:")
for r in res[:5]:
    print(" ", r[0], "->", r[4][:180])

print("\n=== misc URLs ===")
for p in ["sitemap.xml", "sitemap-index.xml", "sitemap_index.xml", "robots.txt", "about.html", "privacy.html", "glossary.html", "browse.html", "page08-electrical.html", "page500-story-home-journey.html"]:
    st, body, ct = get(p)
    print(f"{p:42} {st} {ct[:30]:32} bytes={len(body):6} title={re.search(r'<title>(.*?)</title>', body, re.I).group(1)[:60] if '<title>' in body else ''}")
