import os
root = "content"
srcs = set()
for l in open(f"{root}/_redirects", encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))
for f in sorted(os.listdir(root)):
    if f.endswith(".html") and f not in srcs and any(k in f for k in ("sink", "hearing", "deck")):
        print(f)