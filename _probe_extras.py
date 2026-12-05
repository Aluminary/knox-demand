#!/usr/bin/env python3
import json, os, re, urllib.request
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"
d = json.load(open("search-index.json", encoding="utf-8"))
index_slugs = {p["slug"] for p in d["pages"]}

root = {f for f in os.listdir(".") if f.endswith(".html")}
content = {f for f in os.listdir("content") if f.endswith(".html")}
print("root html:", len(root), "content html:", len(content), "index:", len(index_slugs))

def norm(s):
    return re.sub(r"\.html?$", "", s).lower()

root_norm = {norm(f): f for f in root}
index_norm = {norm(s): s for s in index_slugs}
print("root normalized unique:", len(root_norm), "index normalized unique:", len(index_norm))

extra_root = sorted(set(root_norm) - set(index_norm))
print("\nroot files NOT in index:", len(extra_root))
print(extra_root[:40])
print("\nexample raw pairs:", [(root_norm[e], index_norm.get(e)) for e in extra_root[:5]])

extra_content = sorted(set(content) - index_slugs)
print("\ncontent files NOT in index:", len(extra_content))
print(extra_content[:40])

# exact duplicate names in root (case-insensitive)
c = Counter(f.lower() for f in root)
dups = {k: v for k, v in c.items() if v > 1}
print("\nduplicate root names (case-insensitive):", len(dups), list(dups.items())[:10])

def get(path, timeout=15):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

print("\n=== live test of 20 root extras ===")
for e in extra_root[:20]:
    st, body = get("/" + e[:-5])
    title = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    title = re.sub(r"\s+", " ", title.group(1)).strip() if title else None
    print(f"{e:60} {st} len={len(body):6} title={title!r}")
