import os, re, json

ROOT = "content"
SITE = {"index.html", "browse.html", "search.html", "404.html"}

def words(f):
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    s = re.sub(r"<script.*?</script>", " ", t, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return len(re.sub(r"\s+", " ", s).split())

def body_words(f):
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    m = re.search(r"<main[^>]*>(.*)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    body = re.sub(r"<header.*?</header>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<nav.*?</nav>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<footer.*?</footer>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())

def meta(t, name):
    m = re.search(r'<meta[^>]*name=["\']' + name + r'["\'][^>]*content="([^"]*)"', t, re.I)
    if not m:
        m = re.search(r'<meta[^>]*content="([^"]*)"[^>]*name=["\']' + name + r'["\']', t, re.I)
    return m.group(1) if m else ""

def title(t):
    m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

redir = set()
for line in open(os.path.join(ROOT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        redir.add(line.split()[0].lstrip("/"))

si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p.get("slug") for p in si.get("pages", [])}
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
sm_slugs = set(re.findall(r"<loc>https://knox-demand\.pages\.dev/([^<]+)</loc>", sm))
browse = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
br_slugs = set(re.findall(r'href="(page[^"]+)"', browse))

live = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html") and f not in SITE and f not in redir]
print("live files:", len(live))
print("sitemap:", len(sm_slugs), "search:", len(si_slugs), "browse cards:", browse.count('class="card"'))

thin = [(body_words(f), f) for f in live if body_words(f) < 550]
print("live under 550 body:", len(thin))
for w, f in sorted(thin):
    print(" ", w, f, "chrome" if f in ("about.html", "contact.html", "privacy.html", "terms.html") else "ARTICLE")

bad_desc = []
bad_title = []
for f in live:
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    d = meta(t, "description")
    ti = len(title(t))
    if len(d) < 150 or len(d) > 160 or "See more" in d:
        bad_desc.append((f, len(d), d[:80]))
    if ti < 50 or ti > 60:
        bad_title.append((f, ti, title(t)[:70]))
print("live desc issues:", len(bad_desc))
for x in bad_desc:
    print(" ", x)
print("live title issues:", len(bad_title))
for x in bad_title:
    print(" ", x)

print("page284 refs:", sum(1 for f in live if "page284_phone" in open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()))
print("page62 body:", body_words("page62_hvac-energy-repair.html"))
print("page194 body:", body_words("page194_refrigerator-refrigerator-repair-guide.html"))