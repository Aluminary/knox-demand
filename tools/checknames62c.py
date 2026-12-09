import os
srcs = set()
for line in open("content/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

keys = ["carpet", "tile", "hardwood", "vinyl", "laminate", "flooring", "home-repair-home-repairs"]
for f in sorted(os.listdir("content")):
    if not f.endswith(".html"):
        continue
    if any(k in f for k in keys):
        print(("REDIR " if f in srcs else "live  ") + f)