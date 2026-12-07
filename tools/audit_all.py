import os, re, json

root = "content"
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html",
          "contact.html", "terms.html", "privacy.html"}
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs and f not in chrome]

rows = []
for f in live:
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0] if "<body>" in h else h
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(re.findall(r"[A-Za-z0-9']+", text))
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    faqs = h.count('class="faq"')
    rels = len(re.findall(r'<li><a href="([^"]+)">', body))
    imgs = re.findall(r'<img src="([^"]+)"', h)
    ok_img = len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0]))
    ok_meta = bool(t) and bool(d) and 50 <= len(t.group(1).strip()) <= 60 and 150 <= len(d.group(1)) <= 160
    ok = words >= 550 and ok_meta and faqs == 4 and rels == 5 and ok_img
    rows.append((words, f, ok_meta, faqs, rels, ok_img, ok))

thin = sorted([r for r in rows if r[0] < 550])
notok = [r for r in rows if r[0] >= 550 and not r[6]]
print("live:", len(rows))
print("finished:", sum(1 for r in rows if r[6]))
print("thin <550:", len(thin))
print("550+ but other issue:", len(notok))
print("\nTHIN:")
for w, f, *_ in thin:
    print(f"{w:5d}  {f}")
print("\n550+ issues:")
for r in sorted(notok)[:30]:
    print(r[1], r[0], "meta", r[2], "faq", r[3], "rel", r[4], "img", r[5])