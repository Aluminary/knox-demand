import os, re

root = "content"
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html", "privacy.html"}
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs and f not in chrome]

finished = []
thin = []
meta_bad = []
for f in live:
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0] if "<body>" in h else ""
    text = re.sub(r"<[^>]+>", " ", body)
    words = len(text.split())
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    imgs = re.findall(r'<img src="([^"]+)"', h)
    ok_meta = bool(t) and bool(d)
    if ok_meta:
        t = re.sub(r"\s+", " ", t.group(1)).strip()
        d = d.group(1)
        ok_meta = 50 <= len(t) <= 60 and 150 <= len(d) <= 160
    ok_faq = h.count('class="faq"') == 4
    ok_rel = len(re.findall(r'<li><a href="([^"]+)">', body)) == 5
    ok_img = len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0]))
    if words >= 550 and ok_meta and ok_faq and ok_rel and ok_img:
        finished.append(f)
    elif words < 550:
        thin.append((words, f))
    else:
        meta_bad.append((f, words, ok_meta, ok_faq, ok_rel, ok_img))

print("article pages:", len(live))
print("finished (550+ words, title/desc 50-60/150-160):", sum(1 for f in live if (lambda h: (len(re.sub(r'<[^>]+>', ' ', h.split('<body>', 1)[1].split('</body>', 1)[0])) if '<body>' in h else 0) >= 550 and (lambda t, d: bool(t) and bool(d) and 50 <= len(t) <= 60 and 150 <= len(d) <= 160)(*(lambda m: (re.sub(r'\s+', ' ', m.group(1)).strip(), m.group(1)) if m else (None, None))(re.search(r'<title>(.*?)</title>', open(os.path.join(root, f), encoding='utf-8', errors='ignore').read(), re.S | re.I) if False else None)) else 0) for f in []))
print("finished (550+ words, title/desc 50-60/150-160):", sum(1 for f in live if (lambda h: (len(re.sub(r'<[^>]+>', ' ', h.split('<body>', 1)[1].split('</body>', 1)[0])) if '<body>' in h else 0) >= 550 and (lambda t, d: bool(t) and bool(d) and 50 <= len(t) <= 60 and 150 <= len(d) <= 160)(*(lambda m: (re.sub(r'\s+', ' ', m.group(1)).strip(), m.group(1)) if m else (None, None))(re.search(r'<title>(.*?)</title>', h, re.S | re.I), re.search(r'<meta name="description" content="([^"]*)"', h, re.I)) if False else (None, None)) else 0) for f in []))
print("finished (550+ words, title/desc 50-60/150-160, 4 faqs, 5 related, image):", len(finished))
print("thin under 550:", len(thin))
print("550+ but metadata/faq/related/image issue:", len(meta_bad))
for x in sorted(meta_bad)[:15]:
    print("  META", x)