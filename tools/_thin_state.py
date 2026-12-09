import os, re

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

redir = set()
for line in open(os.path.join(ROOT, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        redir.add(line.split()[0].lstrip("/"))

si = set()
import json
d = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si = {p.get("slug") for p in d.get("pages", [])}
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
sm_slugs = set(re.findall(r"<loc>https://knox-demand\.pages\.dev/([^<]+)</loc>", sm))
browse = open(os.path.join(ROOT, "browse.html"), encoding="utf-8").read()
br = set(re.findall(r'href="(page[^"]+)"', browse))

neither = []
for f in sorted(os.listdir(ROOT)):
    if not f.endswith(".html") or f in SITE:
        continue
    if body_words(f) >= 550:
        continue
    if f in redir or f in sm_slugs or f in si or f in br:
        continue
    neither.append((body_words(f), f))

print("thin total:", sum(1 for f in os.listdir(ROOT) if f.endswith('.html') and f not in SITE and body_words(f) < 550))
print("thin in redirects:", sum(1 for f in os.listdir(ROOT) if f.endswith('.html') and f not in SITE and body_words(f) < 550 and f in redir))
print("thin live (sitemap/search/browse):", sum(1 for f in os.listdir(ROOT) if f.endswith('.html') and f not in SITE and body_words(f) < 550 and (f in sm_slugs or f in si or f in br)))
print("thin neither:", len(neither))
for w, f in sorted(neither)[:50]:
    print(w, f)