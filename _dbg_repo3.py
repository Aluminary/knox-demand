import os, re, json, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

print("=== specific repo files ===")
for f in ["sitemap.xml", "robots.txt", "_redirects", "_headers", "package.json"]:
    print(f, os.path.exists(f), os.path.getsize(f) if os.path.exists(f) else "")

if os.path.exists("sitemap.xml"):
    s = open("sitemap.xml", encoding="utf-8", errors="replace").read()
    locs = re.findall(r"<loc>(.*?)</loc>", s)
    print("sitemap locs:", len(locs), locs[:3])

si = json.load(open("/tmp/si.json"))["pages"]
si_slugs = {p["slug"] for p in si}
print("\nsi total:", len(si_slugs))
print("index.html in si:", "index.html" in si_slugs)

# test sample repo-only slugs live
import glob, os
files = {os.path.basename(f)[:-5] for f in glob.glob("page*.html")}
only = sorted(files - si_slugs)
print("\nrepo page files not in SI:", len(only), only[:10])
test = only[:8]
for slug in test:
    try:
        req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=15) as r:
            code, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        code, body = e.code, b""
    print("  ", slug, code, len(body), "homepage-like" if b"How Much House Can I Afford" in body or b"Every Homeowner Question" in body[:2000] else "")
