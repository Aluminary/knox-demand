import re, os

base = r"C:\Users\Nathans first comput\knox\content"
for f in ["page08-electrical.html", "page500-story-home-journey.html.html", "page501-story-home-fixes-planting.html.html"]:
    p = os.path.join(base, f)
    txt = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", txt, re.S | re.I)
    h1txt = re.sub(r"<[^>]+>", " ", h1.group(1)).strip() if h1 else "NONE"
    print("\n=====", f, "bytes", len(txt))
    print("title:", t.group(1).strip()[:140] if t else "NONE")
    print("h1:", h1txt[:140])
    print("has meta desc:", bool(re.search(r'<meta name="description"', txt, re.I)))
    print("has canonical:", 'rel="canonical"' in txt)
    print("text preview:", re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt))[:300])