import json, os, re
ROOT = "C:/Users/Nathans first comput/knox"
CONTENT = os.path.join(ROOT, "content")

for f in ["page08-electrical.html", "about.html", "browse.html", "glossary.html",
          "page500-story-home-journey.html", "page501-story-home-fixes-planting.html",
          "search.html", "page01-afford.html"]:
    p = os.path.join(CONTENT, f)
    if not os.path.exists(p):
        print(f"{f}: MISSING in content/")
        continue
    t = open(p, encoding="utf-8", errors="replace").read()
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.I | re.S)
    meta = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', t, re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.I | re.S)
    print(f"{f}: bytes={len(t)} title={re.sub(chr(60)+'/?'+chr(62), '', title.group(1))[:70] if title else None!r} meta={'yes' if meta else 'NO'} h1={re.sub(chr(60)+'/?'+chr(62), '', h1.group(1))[:50] if h1 else None!r}")

print("\n--- content/search-index.json ---")
d = json.load(open(os.path.join(CONTENT, "search-index.json"), encoding="utf-8"))
pages = d.get("pages", d) if isinstance(d, dict) else d
slugs = [e.get("slug") for e in pages]
print("entries", len(pages), "unique", len(set(slugs)), "dupes", len(slugs) - len(set(slugs)))
print("no desc", sum(1 for e in pages if not e.get("description")), "no kw", sum(1 for e in pages if not e.get("keywords")))
print("first slugs", slugs[:5], "last", slugs[-5:])

print("\n--- root/search-index.json ---")
p = os.path.join(ROOT, "search-index.json")
if os.path.exists(p):
    d2 = json.load(open(p, encoding="utf-8"))
    pages2 = d2.get("pages", d2) if isinstance(d2, dict) else d2
    s2 = [e.get("slug") for e in pages2]
    print("entries", len(pages2), "unique", len(set(s2)), "dupes", len(s2) - len(set(s2)))
else:
    print("MISSING")
