import os, re

ROOT = "content"

def desc_of(t):
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', t, re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*name=["\']description["\']', t, re.I)
    return m.group(1) if m else ""

def title_of(t):
    m = re.search(r"<title>(.*?)</title>", t, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""

for f in sorted(os.listdir("content")):
    if not f.endswith(".html"):
        continue
    t = open(os.path.join("content", f), encoding="utf-8", errors="ignore").read()
    d = desc_of(t)
    if "See more" in d or len(d) < 150 or len(d) > 160:
        print(len(d), f, "|", title_of(t)[:70])
        print("   ", d)