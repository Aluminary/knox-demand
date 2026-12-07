import os, re
root = "content"
srcs = set()
for l in open(f"{root}/_redirects", encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html", "privacy.html"}
stories = {"page500-story-home-journey.html", "page501-story-home-fixes-planting.html"}
article = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in srcs or f in chrome or f in stories:
        continue
    article.append(f)
thin = []
for f in article:
    h = open(f"{root}/{f}", encoding="utf-8", errors="ignore").read()
    b = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    b = re.sub(r"<[^>]+>", " ", b)
    w = len(re.findall(r"[A-Za-z0-9']+", b))
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    ti = len(re.sub(r"\s+", " ", t.group(1)).strip()) if t else 0
    de = len(d.group(1).strip()) if d else 0
    if w < 550 or ti < 50 or ti > 60 or de < 150 or de > 160:
        thin.append((f, w, ti, de))
print("live html:", len([f for f in os.listdir(root) if f.endswith(".html") and f not in srcs]))
print("article pages (excl chrome/stories):", len(article))
print("thin/metadata:", len(thin))
print("finished:", len(article) - len(thin))
print("of which stories excluded:", len(stories))
print("chrome:", len(chrome))