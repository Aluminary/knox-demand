import json, urllib.request, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": UA})
d = json.load(urllib.request.urlopen(req, timeout=60))
pages = d["pages"] if isinstance(d, dict) else d
print("type:", type(d), "len:", len(pages))
print("keys of first:", list(pages[0].keys()))
print(json.dumps(pages[0], indent=1)[:1200])
print("\nslug counts: index.html =", sum(1 for p in pages if p.get("slug") == "index.html"))
print("search.html in si:", any(p.get("slug") == "search.html" for p in pages))
print("dup slugs:", [s for s, c in collections.Counter(p.get("slug") for p in pages).items() if c > 1][:10])
print("total with dup:", sum(1 for s, c in collections.Counter(p.get("slug") for p in pages).items() if c > 1))
print("suffixes:", collections.Counter(str(p.get("slug","")).split(".")[-1] for p in pages))