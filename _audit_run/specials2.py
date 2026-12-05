import re, os, json

for f in ["about.html", "glossary.html", "page08-electrical.html", "search.html"]:
    p = os.path.join("content", f)
    h = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    t = t.group(1).strip() if t else ""
    m = re.findall(r'<meta\s+name="description"\s+content="(.*?)"', h, re.S | re.I)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)
    ld = re.findall(r'application/ld\+json[^>]*>(.*?)</script>', h, re.S | re.I)
    print(f"\n=== {f} ({os.path.getsize(p)}B) ===")
    print(f"  title len={len(t)}: {t[:90]}")
    print(f"  meta count={len(m)} len={len(m[0]) if m else 0}")
    print(f"  h1 count={len(h1)} | {re.sub(chr(60)+'/?[^>]*'+chr(62), '', h1[0])[:70] if h1 else 'NONE'}")
    print(f"  jsonld blocks={len(ld)} sizes={[len(x) for x in ld]}")
    print(f"  canonical={'yes' if 'rel=\"canonical\"' in h else 'NO'}")
    print(f"  has '&amp;' in title: {'&amp;' in t}")