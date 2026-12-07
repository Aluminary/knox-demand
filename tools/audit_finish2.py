import os, re

root = "content"
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html", "privacy.html"}
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs and f not in chrome]

word_done = []
strict = []
thin = []
for f in live:
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    body = h.split("<body>", 1)[1].split("</body>", 1)[0] if "<body>" in h else ""
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    d = re.search(r'<meta name="description" content="([^"]*)"', h, re.I)
    tt = re.sub(r"\s+", " ", t.group(1)).strip() if t else ""
    dd = d.group(1) if d else ""
    meta = bool(tt) and bool(dd) and 50 <= len(tt) <= 60 and 150 <= len(dd) <= 160
    imgs = re.findall(r'<img src="([^"]+)"', h)
    if words >= 550 and meta:
        word_done.append(f)
    if words >= 550 and meta and h.count('class="faq"') == 4 and len(re.findall(r'<li><a href="([^"]+)">', h)) == 5 and len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0])):
        strict.append(f)
    if words < 550:
        thin.append((words, f))

print("article pages:", len(live))
print("550+ words and title/desc in range:", len(word_done))
print("full batch standard (plus 4 faqs, 5 related, image):", len(strict))
print("thin under 550:", len(thin))
print("thinnest 12:")
for w, f in sorted(thin)[:12]:
    print(f"{w:5d}  {f}")