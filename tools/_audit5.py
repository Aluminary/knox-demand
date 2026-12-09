import os, re, json

ROOT = "content"
SITE = {"index.html", "browse.html", "search.html", "404.html"}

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

def total_words(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    s = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return len(re.sub(r"\s+", " ", s).split())

si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p.get("slug") for p in si.get("pages", [])}
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
sm_slugs = set(re.findall(r"<loc>https://knox-demand\.pages\.dev/([^<]+)</loc>", sm))
browse = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
br_slugs = set(re.findall(r'href="(page[^"]+)"', browse))

print("indexed pages with body<550:")
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html") or f in SITE:
        continue
    if f in sm_slugs or f in si_slugs or f in br_slugs:
        b = body_words(os.path.join(ROOT, f))
        if b < 550:
            print(b, total_words(os.path.join(ROOT, f)), f, "sitemap" if f in sm_slugs else "", "search" if f in si_slugs else "", "browse" if f in br_slugs else "")

print("\nbrowse pages with body<550:")
for f in sorted(br_slugs):
    if f.endswith(".html") and os.path.exists(os.path.join(ROOT, f)):
        b = body_words(os.path.join(ROOT, f))
        if b < 550:
            print(b, f)