import os, re, glob

root = "content"
missing = []
checked = 0
for p in glob.glob(root + "/*.html"):
    s = open(p, encoding="utf-8", errors="ignore").read()
    for m in re.finditer(r'(?:src|href)="([^"]+)"', s, re.I):
        u = m.group(1).split("#")[0].split("?")[0]
        if not u or u.startswith(("http://", "https://", "mailto:", "tel:", "data:", "//")):
            continue
        if u.startswith("/"):
            u = u.lstrip("/")
        if u.endswith("/"):
            u += "index.html"
        if not (os.path.exists(os.path.join(root, u)) or os.path.exists(os.path.join(root, u + ".html"))):
            missing.append((os.path.basename(p), u))
        checked += 1
print("refs checked:", checked)
print("missing:", len(missing))
seen = set()
for f, u in missing:
    if (f, u) in seen:
        continue
    seen.add((f, u))
    print(f, "->", u)
