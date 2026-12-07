import requests, json, hashlib, re
BASE = "https://knox-demand.pages.dev"
r = requests.get(BASE + "/search-index.json", timeout=60)
print("SI", r.status_code, len(r.text))
si = r.json()
pages = si.get("pages", si) if isinstance(si, dict) else si
print("pages", len(pages), "unique", len({p["slug"] for p in pages}))
print("sample", json.dumps(pages[0])[:300])
slugs = {p["slug"] for p in pages}
print("missing page500/501/08:", [s for s in ["page500-story-home-journey.html","page501-story-home-fixes-planting.html","page08-electrical.html"] if s not in slugs])

for p in ["/definitely-not-a-real-page-98765", "/page500-story-home-journey", "/page501-story-home-fixes-planting", "/page08-electrical"]:
    url = BASE + p
    rr = requests.get(url, timeout=30)
    h = rr.text
    t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    print(p, rr.status_code, len(h), (t.group(1).strip()[:90] if t else "NO TITLE"), "md5", hashlib.md5(h.encode()).hexdigest()[:8])
