import re, os, json

def info(f):
    t = open(f, encoding="utf-8", errors="replace").read()
    title = re.search(r"<title>(.*?)</title>", t, re.S)
    meta = re.search(r'<meta name="description" content="([^"]*)"', t, re.S)
    lds = re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', t, re.S)
    types = []
    dbl = 0
    for b in lds:
        try:
            o = json.loads(b)
        except Exception:
            continue
        items = o if isinstance(o, list) else [o]
        for x in items:
            if isinstance(x, dict):
                types.append(x.get("@type"))
                if "https://https://" in json.dumps(x):
                    dbl += 1
    return len(t), (title.group(1).strip()[:80] if title else None), (meta.group(1)[:80] if meta else None), types, dbl

print("=== repo template pages ===")
for f in ["page01-afford.html", "page07-toilet.html", "page240_home-improvement-home-improvements.html", "page153_DIY-diy.html", "page20-toddler-bed.html", "page19-bed-bug-bites.html"]:
    if os.path.exists(f):
        n, t, m, types, dbl = info(f)
        print(f"\n{f} len={n} dbl={dbl}")
        print("  title:", t)
        print("  meta:", m)
        print("  types:", types)
    else:
        print(f, "MISSING")

print("\n=== does any repo page include BreadcrumbList/Organization? ===")
import glob
bc = org = 0
examples = []
for f in glob.glob("page*.html"):
    t = open(f, encoding="utf-8", errors="replace").read()
    if "BreadcrumbList" in t:
        bc += 1
        if len(examples) < 3:
            examples.append(f)
    if "Organization" in t:
        org += 1
print("pages with BreadcrumbList:", bc, "with Organization:", org)
print("examples:", examples)