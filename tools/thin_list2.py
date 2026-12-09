import os, re

root = "content"
skip = {"404.html", "search.html", "contact.html", "terms.html", "index.html",
        "browse.html", "glossary.html", "sitemap.xml", "search-index.json"}
rows = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in skip:
        continue
    s = re.findall(r"<title>(.*?)</title>", open(os.path.join(root, f), encoding="utf-8").read(), re.S | re.I)
    d = re.findall(r'<meta name="description" content="([^"]*)"', open(os.path.join(root, f), encoding="utf-8").read(), re.I)
    txt = open(os.path.join(root, f), encoding="utf-8").read()
    words = len(re.sub(r"<[^>]+>", " ", txt).split())
    if 400 <= words < 550:
        rows.append((words, f, s[0][:100] if s else "", d[0][:60] if d else ""))
for w, f, t, d in sorted(rows):
    print(w, "|", f, "|", t, "|", d)
print("count", len(rows))
