import os, re, json

ROOT = "content"
SITE = {"index.html", "browse.html", "search.html", "404.html"}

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

def title(f):
    t = open(f, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

files = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html") and f not in SITE]
# inbound link counts: normalize /page... and page....html
links = {f: set() for f in files}
for f in files:
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()
    for m in re.finditer(r'href="([^"]+)"', t, re.I):
        l = m.group(1)
        if l.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#", "http")):
            continue
        l = l.split("#")[0].split("?")[0].lstrip("/")
        if l.endswith(".html"):
            pass
        elif l.startswith("page") and "/" not in l:
            l = l + ".html"
        else:
            continue
        if l in links:
            links[l].add(f)

si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p.get("slug") for p in si.get("pages", [])}
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
sm_slugs = set(re.findall(r"<loc>https://knox-demand\.pages\.dev/([^<]+)</loc>", sm))
browse = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
br_slugs = set(re.findall(r'href="(page[^"]+)"', browse))

rows = []
for f in files:
    w = body_words(f)
    if w < 550:
        rows.append((len(links[f]), w, f, "sitemap" if f in sm_slugs else "", "search" if f in si_slugs else "", "browse" if f in br_slugs else ""))

print("thin total:", len(rows))
print("top by inbound:")
for n, w, f, a, b, c in sorted(rows, reverse=True)[:30]:
    print(n, w, f, a, b, c)