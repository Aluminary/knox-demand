import os, re, glob

print("=== repo root files ===")
for f in sorted(os.listdir(".")):
    if os.path.isfile(f) and not f.startswith("."):
        print(f, os.path.getsize(f))

print("\n=== sitemap/robots in repo ===")
for f in ["sitemap.xml", "robots.txt", "_redirects", "_headers"]:
    print(f, os.path.exists(f))

print("\n=== deployed vs repo meta tag check ===")
# count pages with malformed meta in repo
broken = []
for f in glob.glob("page*.html"):
    t = open(f, encoding="utf-8", errors="replace").read()
    if re.search(r'(?<!<)name="description"', t) and '<meta name="description"' not in t:
        broken.append(f)
print("repo pages with bare name=description:", len(broken), broken[:10])

# check deployed page01/19 meta
import urllib.request
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
for slug in ["page01-afford", "page19-bed-bug-bites", "page07-toilet"]:
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = r.read().decode("utf-8", "replace")
    print("\n### deployed", slug, len(d))
    print("has <meta name=description:", '<meta name="description"' in d)
    print("bare name=description:", bool(re.search(r'(?<!<)name="description"', d)))
    i = d.find("<title>")
    print(d[i:i+900][:900])