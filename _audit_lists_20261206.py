import json, urllib.request, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except Exception as e:
        return 0, str(e).encode()

st, data = get("/sitemap.xml")
text = data.decode("utf-8", "replace") if isinstance(data, bytes) else str(data)
print("SITEMAP", st, "bytes", len(data), "locs", text.count("<loc>"))
print(text[:1200])

st, data = get("/search-index.json")
try:
    idx = json.loads(data)
    pages = idx.get("pages", idx) if isinstance(idx, dict) else idx
    print("\nSEARCH-INDEX", st, "count", len(pages))
    print("keys:", list(pages[0].keys()) if pages else "none")
    slugs = [p.get("slug") for p in pages]
    print("unique slugs:", len(set(slugs)))
    print("first slug:", slugs[0], "last:", slugs[-1])
    print("first page:", json.dumps(pages[0])[:600])
except Exception as e:
    print("SI parse error", e, data[:300])