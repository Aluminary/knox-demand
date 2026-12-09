import os, re, json

ROOT = "content"
SITE = {"index.html", "browse.html", "search.html", "404.html"}

def words(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    s = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return len(re.sub(r"\s+", " ", s).split())

def meta(t, name):
    m = re.search(r'<meta[^>]+name=["\']' + name + r'["\'][^>]*content=["\']([^"\']*)', t, re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*name=["\']' + name + r'["\']', t, re.I)
    return m.group(1) if m else ""

def title(t):
    m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p.get("slug") for p in si.get("pages", [])}
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
sm_slugs = set(re.findall(r"<loc>https://knox-demand\.pages\.dev/([^<]+)</loc>", sm))
browse = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
br_slugs = set(re.findall(r'href="(page[^"]+)"', browse))

print("=== total<550 and indexed (sitemap/search/browse) ===")
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html") or f in SITE:
        continue
    w = words(os.path.join(ROOT, f))
    if w < 550 and (f in sm_slugs or f in si_slugs or f in br_slugs):
        print(w, f, "sitemap" if f in sm_slugs else "", "search" if f in si_slugs else "", "browse" if f in br_slugs else "")

print("=== total<550 count by membership ===")
from collections import Counter
c = Counter()
for f in os.listdir(ROOT):
    if not f.endswith(".html") or f in SITE:
        continue
    if words(os.path.join(ROOT, f)) < 550:
        c["sitemap" if f in sm_slugs else "-"] += 1
print(c)

print("=== meta issues ===")
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html") or f in SITE:
        continue
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    ti = len(title(t))
    de = len(meta(t, "description"))
    if ti < 50 or ti > 60 or de < 150 or de > 160 or "See more." in meta(t, "description"):
        print(len(title(t)), de, f, "|", title(t)[:70], "|", meta(t, "description")[:120])