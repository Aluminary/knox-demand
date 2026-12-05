import json, re, os, glob, collections, urllib.request, urllib.error

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(path, timeout=25):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read()
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.geturl(), e.read()
        except Exception:
            return e.code, e.geturl(), b""

print("=== sitemap / robots ===")
for p in ["/sitemap.xml", "/robots.txt", "/search-index.json"]:
    s, f, b = get(p)
    print(p, s, len(b))

print("\n=== repo templates ===")
for f in sorted(glob.glob("*.html"))[:0]:
    pass
# look at one article file and one FAQ page
for f in ["page01-afford.html", "page19-bed-bug-bites.html"]:
    if os.path.exists(f):
        t = open(f, encoding="utf-8", errors="replace").read()
        print("\n###", f, len(t))
        for m in re.finditer(r'<title>.*?</title>|name="description"[^>]*>', t, re.S):
            print("HEAD TAG:", repr(m.group(0)[:300]))
        for m in re.finditer(r'https://https://[^"\\ ]*', t):
            print("DOUBLED DOMAIN:", m.group(0)[:160])
            break
