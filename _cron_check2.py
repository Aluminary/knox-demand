import os, json

root = "/c/Users/Nathans first comput/knox"
local_pages = sorted(f for f in os.listdir(root) if f.endswith(".html"))
print("root html count:", len(local_pages))
print("index.html present:", "index.html" in local_pages)
print("sample:", local_pages[:5], "...", local_pages[-5:])

req = __import__("urllib.request").request
d = json.load(__import__("urllib.request").urlopen(req.Request(
    "https://5cd66aa1.knox-demand.pages.dev/search-index.json", headers={"User-Agent": "Mozilla/5.0"})))
slugs = set(p.get("slug") for p in d.get("pages", []))
missing = [s for s in local_pages if s not in slugs]
extra = [s for s in slugs if s not in set(local_pages)]
print("local missing from index:", len(missing), missing[:30])
print("index not local:", len(extra), extra[:30])
print("local html but not index:", len(missing))