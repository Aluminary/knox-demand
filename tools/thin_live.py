import os, json
from bs4 import BeautifulSoup

root = "content"
srcs = set()
for line in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

static = {"index.html", "browse.html", "search.html", "contact.html", "terms.html",
          "glossary.html", "sitemap.xml"}
idx = {p.get("slug"): p for p in json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))["pages"]}

rows = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in srcs:
        continue
    raw = open(os.path.join(root, f), encoding="utf-8").read()
    s = BeautifulSoup(raw, "html.parser")
    w = len(s.get_text(" ", strip=True).split())
    if w < 550:
        t = s.title.get_text(" ", strip=True) if s.title else ""
        rows.append((w, f, t[:110], len(raw)))

print("thin:", len(rows))
for w, f, t, n in sorted(rows):
    print(f"{w:4d} {f} | {t}")
print("non-static <550:", sum(1 for _, f, _, _ in rows if f not in static))
