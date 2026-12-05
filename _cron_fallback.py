import urllib.request, hashlib, re
BASE="https://5cd66aa1.knox-demand.pages.dev"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
def get(path):
    try:
        r=urllib.request.urlopen(urllib.request.Request(BASE+path, headers={"User-Agent":UA}), timeout=30)
        return r.status, r.headers.get("Content-Type"), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type"), e.read()
h_index=get("/index.html")[2]
for p in ["/about.html","/glossary.html","/home.html","/search.html","/page100_exterior-exterior-repair-cost.html","/page08-electrical.html","/sitemap.xml","/robots.txt"]:
    st,ct,body=get(p)
    print(p, st, ct, "len", len(body), "sha", hashlib.sha256(body).hexdigest()[:12], "same_as_index", hashlib.sha256(body).hexdigest()==hashlib.sha256(h_index).hexdigest())
    if "sitemap" in p or "robots" in p:
        print("   ", body[:300])
print("extensionless page01:", get("/page01-afford")[0], get("/page01-afford")[1])
print("html page01:", get("/page01-afford.html")[0], get("/page01-afford.html")[1])