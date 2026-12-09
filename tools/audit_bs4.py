import os, sys
from bs4 import BeautifulSoup

root = "content"
srcs = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html",
          "contact.html", "terms.html", "privacy.html", "404.html", "business.html"}
live = [f for f in sorted(os.listdir(root))
        if f.endswith(".html") and f not in srcs and f not in chrome]

rows = []
for f in live:
    soup = BeautifulSoup(open(os.path.join(root, f), encoding="utf-8", errors="ignore").read(), "html.parser")
    words = len(soup.get_text(" ", strip=True).split())
    t = soup.title.get_text(" ", strip=True) if soup.title else ""
    dm = soup.find("meta", attrs={"name": "description"})
    d = dm.get("content", "") if dm else ""
    faqs = len(soup.select("div.faq"))
    rel = len(soup.select("div.related ul li a"))
    imgs = soup.find_all("img")
    ok_img = len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0].get("src", "")))
    ok = (words >= 550 and 50 <= len(t) <= 60 and 150 <= len(d) <= 160
          and faqs >= 4 and rel >= 5 and ok_img)
    rows.append((words, f, ok, faqs, rel, ok_img))

print("live:", len(rows))
print("finished:", sum(1 for r in rows if r[2]))
thin = [r for r in rows if r[0] < 550]
print("thin:", len(thin))
for w, f, *_ in sorted(thin):
    print(f"{w:5d}  {f}")