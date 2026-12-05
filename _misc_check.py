import os, re, hashlib, json

home = open("index.html", "rb").read()
print("index.html:", len(home), hashlib.md5(home).hexdigest()[:12])
for f in ["sitemap.xml", "robots.txt"]:
    b = open(f, "rb").read()
    print(f, len(b), hashlib.md5(b).hexdigest()[:12], "==index" if hashlib.md5(b).hexdigest() == hashlib.md5(home).hexdigest() else "DIFF", b[:80])

print("\n=== sample unindexed pages ===")
for f in ["page100_exterior-exterior-repair-cost.html", "page101_exterior-exterior-repair-services.html", "page106_interior-interior-repairs.html", "page08-electrical.html"]:
    if not os.path.exists(f):
        print(f, "MISSING"); continue
    t = open(f, encoding="utf-8", errors="replace").read()
    title = re.search(r"<title>(.*?)</title>", t, re.S)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    print(f, "len", len(t), "| title", (title.group(1).strip()[:70] if title else None), "| h1s", len(h1))

print("\n=== all 1163 page files: title/meta presence ===")
import glob
tot = 0
no_title = 0
no_meta = 0
empty = 0
for f in glob.glob("page*.html"):
    tot += 1
    t = open(f, encoding="utf-8", errors="replace").read()
    if not re.search(r"<title>\s*\S", t):
        no_title += 1
    if '<meta name="description"' not in t and "name=\"description\"" not in t:
        no_meta += 1
print("total", tot, "no title", no_title, "no meta at all", no_meta)

print("\n=== sitemap.xml repo content start ===")
print(open("sitemap.xml", encoding="utf-8", errors="replace").read()[:300])
print("\n=== robots.txt repo content start ===")
print(open("robots.txt", encoding="utf-8", errors="replace").read()[:300])