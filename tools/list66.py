import os, re

root = "content"
for f in sorted(os.listdir(root)):
    if not f.endswith(".html"):
        continue
    raw = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    m = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    t = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    if re.search(r"thermostat|chimney|pool", t, re.I):
        print(f"{len(t):3d} {f} | {t[:90]}")
