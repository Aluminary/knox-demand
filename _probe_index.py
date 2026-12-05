#!/usr/bin/env python3
import json, os, re, urllib.request, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
d = json.load(open("search-index.json", encoding="utf-8"))
slugs = [p["slug"] for p in d["pages"]]
print("index entries:", len(slugs), "unique raw:", len(set(slugs)))

def norm(s):
    return re.sub(r"\.html?$", "", s).strip().lower()

ns = [norm(s) for s in slugs]
print("unique normalized:", len(set(ns)))
c = collections.Counter(ns)
print("normalized dup groups:", {k: v for k, v in c.items() if v > 1})

root = {f for f in os.listdir(".") if f.endswith(".html")}
root_norm = {norm(f) for f in root}
print("root html:", len(root), "root norm unique:", len(root_norm))
print("root norm not in index:", len(root_norm - set(ns)))
print("index norm not in root:", len(set(ns) - root_norm))
print("index not in root sample:", sorted(set(ns) - root_norm)[:10])

def get(path, timeout=15):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")

print("\n=== homepage / search ===")
for p in ["/", "/search", "/search.html"]:
    st, body = get(p)
    t = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    print(p, st, len(body), "title:", re.sub(r"\s+", " ", t.group(1)).strip() if t else None)
    print("   h1:", [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip() for x in h1][:2])
    print("   canonical:", re.findall(r'<link[^>]*rel=["\']canonical["\'][^>]*>', body))
    print("   meta robots:", re.findall(r'<meta[^>]*name=["\']robots["\'][^>]*>', body))
    print("   ld types:", re.findall(r'"@type"\s*:\s*"([^"]+)"', body)[:8])

print("\n=== homepage asset refs ===")
st, body = get("/")
for pat in [r'<link[^>]+href="([^"]+\.css)"', r'<img[^>]+src="([^"]+)"', r'<script[^>]+src="([^"]+)"']:
    print(pat, re.findall(pat, body)[:5])

print("\n=== test a few asset paths ===")
for p in ["/style.css", "/logo.png", "/assets/style.css", "/images/logo.png", "/favicon.ico", "/search-index.json"]:
    st, body = get(p)
    print(f"{p:25} {st} len={len(body):6} ctype-start={body[:20]!r}")
