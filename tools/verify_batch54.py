import os, re, sys

root = "content"
srcs = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

ok = True
for fn in ["page14-paint.html", "page164_watch-watch-repair.html", "page62_windows-windows-repair.html"]:
    p = os.path.join(root, fn)
    h = open(p, encoding="utf-8").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0]
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(re.findall(r"[A-Za-z0-9']+", text))
    t = re.search(r"<title>(.*?)</title>", h, re.S).group(1).strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I).group(1)
    imgs = re.findall(r'<img src="([^"]+)"', h)
    rel = re.findall(r'<li><a href="([^"]+)">', body)
    bad_links = [u for u in rel if u in srcs or not os.path.exists(os.path.join(root, u))]
    checks = {
        "title_len": 50 <= len(t) <= 60,
        "desc_len": 150 <= len(d) <= 160,
        "words_550": words >= 550,
        "faqs_4": h.count('class="faq"') == 4,
        "related_5_unique": len(rel) == 5 and len(set(rel)) == 5,
        "links_resolve": not bad_links,
        "img_one_exists": len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0])),
        "table_9_rows": h.count("<tr>") >= 9,
        "no_em_dash": "—" not in h,
        "no_trusted_block": "Trusted resources" not in h,
        "no_old_related_block": "Related guides" not in h,
        "no_self_link": fn not in rel,
        "one_alt": h.count('alt="') == 1,
        "no_ai_word": not any(w in h.lower() for w in ["leverage", "robust", "seamless", "utilize", "delve"]),
    }
    print(fn, words, "words,", len(rel), "related,", h.count("<tr>"), "rows, img", imgs)
    for k, v in checks.items():
        if not v:
            ok = False
            print("   FAIL", k, bad_links if k == "links_resolve" else "")
print("ALL OK" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)