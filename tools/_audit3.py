import os, re, json, collections

ROOT = "content"

def body_words(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<main[^>]*>(.*)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())

browse = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
links = re.findall(r'href="(page[^"]+)"', browse)
c = collections.Counter(links)
dups = {k: v for k, v in c.items() if v > 1}
print("browse links", len(links), "unique", len(c), "dups", dups)

si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p.get("slug") for p in si.get("pages", [])}
print("search index", len(si.get("pages", [])), "unique", len(si_slugs))

sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
sm_slugs = set(re.findall(r"<loc>https://knox-demand\.pages\.dev/([^<]+)</loc>", sm))
print("sitemap", len(sm_slugs))

thin = []
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html") or f in ("index.html", "browse.html", "search.html", "404.html"):
        continue
    w = body_words(os.path.join(ROOT, f))
    if w < 550:
        thin.append((w, f))
print("thin total", len(thin))
print("thin in sitemap", sum(1 for w, f in thin if f in sm_slugs))
print("thin in search", sum(1 for w, f in thin if f in si_slugs))
print("thin not in sitemap", [f for w, f in thin if f not in sm_slugs][:20])
print("--- thinnest 25 ---")
for w, f in sorted(thin)[:25]:
    print(w, f, "sitemap" if f in sm_slugs else "NO-SITEMAP", "search" if f in si_slugs else "no-search")

# duplicate content check: same title+desc or high word similarity among thin
print("--- 3 thinnest browse pages ---")
for w, f in sorted(thin):
    if w < 600 and f in set(links):
        print(w, f)