import os, re, json

ROOT = r"C:/Users/Nathans first comput/knox"
cd = os.path.join(ROOT, "content")
for f in ["page01-afford.html", "page02-preapproval.html", "page03-leaky-faucet.html", "page04-hvac-filter.html", "page05-unclog-sink.html", "page06-electrical.html", "page08-electrical.html", "page500-story-home-journey.html", "page501-story-home-fixes-planting.html"]:
    p = os.path.join(cd, f)
    if not os.path.exists(p):
        print(f, "NOT FOUND")
        continue
    html = open(p, encoding="utf-8", errors="replace").read()
    t = re.search(r"<title>(.*?)</title>", html, re.S)
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', html, re.I | re.S)
    og = re.search(r'<meta[^>]+property=["\']og:description["\'][^>]*content=["\'](.*?)["\']', html, re.I | re.S)
    h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    print(f"\n{f}: len={len(html)}")
    print("  title:", (t.group(1).strip()[:90] if t else None))
    print("  meta desc:", (m.group(1).strip()[:120] if m else None))
    print("  og:desc:", (og.group(1).strip()[:120] if og else None))
    print("  h1:", [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip()[:70] for x in h1[:2]])
    print("  has canonical:", bool(re.search(r'rel=["\']canonical', html, re.I)))
    print("  ld blocks:", len(re.findall(r"application/ld\+json", html)))
    print("  bad host:", html.count("https://https://"))