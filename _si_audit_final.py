import json, urllib.request

LOCAL = json.load(open("search-index.json"))["pages"]
print("local SI entries:", len(LOCAL))
ids = [p.get("id") for p in LOCAL]
print("ids sequential 0..N-1:", ids == list(range(len(ids))), "dup ids:", len(ids) != len(set(ids)))
req_fields = all(all(k in p for k in ("id","slug","title","description","keywords","body_keywords")) for p in LOCAL)
print("all required fields:", req_fields)
slugs = [p["slug"] for p in LOCAL]
print("dup slugs:", len(slugs) != len(set(slugs)))

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    LIVE = json.loads(r.read())["pages"]
print("live SI entries:", len(LIVE))
print("local vs live slugs equal:", set(slugs) == set(p["slug"] for p in LIVE))
print("local-only:", len(set(slugs) - set(p["slug"] for p in LIVE)), "live-only:", len(set(p["slug"] for p in LIVE) - set(slugs)))
print("index in local SI:", "index.html" in slugs, "search.html in local SI:", "search.html" in slugs)