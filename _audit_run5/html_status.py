#!/usr/bin/env python3
import json, os, collections
from concurrent.futures import ThreadPoolExecutor
import urllib.request, urllib.error

BASE = "https://5cd66aa1.knox-demand.pages.dev/"
ROOT = r"C:\Users\Nathans first comput\knox"
UA = {"User-Agent": "Mozilla/5.0 (compatible; SEO-Audit/1.0)"}

idx = json.load(open(os.path.join(ROOT, "content", "search-index.json"), encoding="utf-8"))
slugs = [p["slug"] for p in idx["pages"]]


def get(path):
    try:
        req = urllib.request.Request(BASE + path, headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.getcode(), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, e.url
    except Exception as e:
        return None, str(e)


with ThreadPoolExecutor(max_workers=16) as ex:
    res = list(ex.map(get, slugs))

print("html slug final statuses:", collections.Counter(s for s, _ in res))
print("redirect targets unique:", len({u for _, u in res}))
print("sample:", res[:5])

# 404 behavior / catch-all
for p in ["no-such-page-xyz", "about", "privacy", "glossary", "browse", "page08-electrical", "page500-story-home-journey"]:
    print(p, get(p))
