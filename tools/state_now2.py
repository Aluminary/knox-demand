import os, re, json

root = "content"
srcs = set()
for line in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

html = [f for f in sorted(os.listdir(root)) if f.endswith(".html")]
live = [f for f in html if f not in srcs and f != "404.html"]
print("html:", len(html), "redirects:", len(srcs), "live:", len(live))
idx = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
print("index:", len(idx["pages"]))
print("index missing:", [f for f in live if f not in {p.get("slug") for p in idx["pages"]}][:10])

from bs4 import BeautifulSoup
words = {}
for f in live:
    s = BeautifulSoup(open(os.path.join(root, f), encoding="utf-8").read(), "html.parser")
    words[f] = len(s.get_text(" ", strip=True).split())
print("live <550:", sum(1 for v in words.values() if v < 550))
print("live >=550:", sum(1 for v in words.values() if v >= 550))
print("thinnest live:")
for f, w in sorted(words.items(), key=lambda kv: kv[1])[:20]:
    print(" ", w, f)
