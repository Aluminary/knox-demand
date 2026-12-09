import os
import re
import sys

root = "content"
files = ["page40_hvac-ac-repair.html", "page56_hvac-water-heater-repair.html", "page242_toilet-toilet-repair.html"]
srcs = set()
for line in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

ok = True
for fn in files:
    raw = open(os.path.join(root, fn), encoding="utf-8").read()
    links = re.findall(r'href="([^"]+)"', raw)
    bad = []
    for u in links:
        if u.startswith(("http://", "https://", "mailto:", "tel:", "#")):
            continue
        u = u.split("#")[0]
        if not u:
            continue
        name = u.lstrip("/")
        if name not in srcs and not os.path.exists(os.path.join(root, name)):
            bad.append(u)
    imgs = re.findall(r'<img[^>]+src="([^"]+)"', raw)
    imgbad = [i for i in imgs if not os.path.exists(os.path.join(root, i))]
    print(fn, "links:", len(links), "broken:", bad, "images:", imgbad)
    if bad or imgbad:
        ok = False

# browse coverage
browse = open(os.path.join(root, "browse.html"), encoding="utf-8").read()
for fn in files:
    print(fn, "in browse:", fn in browse)

# index titles
import json
idx = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
for fn in files:
    e = [p for p in idx["pages"] if p.get("slug") == fn]
    print(fn, "index:", e[0]["title"] if e else "MISSING", "|", e[0]["description"][:60] if e else "")

print("OK" if ok else "BROKEN")