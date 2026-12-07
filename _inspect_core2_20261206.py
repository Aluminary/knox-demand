import os, re

ROOT = r"C:/Users/Nathans first comput/knox"
cd = os.path.join(ROOT, "content")
for f in ["about.html", "browse.html", "glossary.html", "privacy.html", "search.html", "index.html", "sitemap.xml"]:
    p = os.path.join(cd, f)
    if not os.path.exists(p):
        print(f"{f:18} MISSING in content/")
        continue
    if f.endswith(".xml"):
        data = open(p, encoding="utf-8", errors="replace").read()
        print(f"{f:18} len={len(data):6} locs={data.count('<loc>')} head={data[:160]!r}")
        continue
    h = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    m = re.search(r'name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.I | re.S)
    print(f"{f:18} len={len(h):6} title={(t.group(1).strip()[:80] if t else None)!r} meta={'yes' if m else 'no'}")