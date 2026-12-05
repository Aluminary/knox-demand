import hashlib, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0"}

def get(p):
    r = urllib.request.urlopen(urllib.request.Request(BASE + "/" + p, headers=UA), timeout=30)
    return r.status, r.headers.get("Content-Type"), r.read()

for p in ["index.html", "sitemap.xml", "robots.txt", "page23_hvac-furnace-repair.html"]:
    s, ct, b = get(p)
    print(f"/{p}: {s} {ct} {len(b)} sha={hashlib.sha256(b).hexdigest()[:16]}")

s, ct, b = get("sitemap.xml")
print("\nsitemap starts:", b[:120])
print("is same as index:", b == get("index.html")[2])