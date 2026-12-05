import os, re
root = "."
broken = []
proper = 0
for fn in sorted(os.listdir(root)):
    if not re.match(r"(page\d+.*|index\.html)\.html$", fn) and fn != "index.html":
        continue
    if not fn.endswith(".html"):
        continue
    try:
        b = open(fn, encoding="utf-8", errors="ignore").read()
    except Exception:
        continue
    # find meta description tags
    tags = re.findall(r"<meta[^>]*name=[\"']description[\"'][^>]*>", b, re.I | re.S)
    if not tags:
        broken.append((fn, "no meta desc tag"))
    else:
        proper += 1
print("files checked, proper meta tags:", proper)
print("files with no proper meta desc tag:", len(broken))
for fn, why in broken[:30]:
    print(fn, why)