import os, re

root = "content"
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs]
print("live html:", len(live))
blobs = []
for f in live:
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    if "what causes it" in h.lower():
        blobs.append((f, len(h)))
print("blob-ish:", len(blobs))
for f, n in blobs:
    print(f"{n:7d}  {f}")