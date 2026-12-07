import os, re, json
from bs4 import BeautifulSoup

root = "content"
srcs = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html",
          "contact.html", "terms.html", "privacy.html", "404.html", "business.html"}

rows = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in chrome or f in srcs:
        continue
    raw = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    s = BeautifulSoup(raw, "html.parser")
    t = s.title.get_text(" ", strip=True) if s.title else ""
    dm = s.find("meta", attrs={"name": "description"})
    d = dm.get("content", "") if dm else ""
    rel = [a.get("href") for a in s.select("div.related ul li a")]
    imgs = s.find_all("img")
    ok = {
        "words": len(s.get_text(" ", strip=True).split()) >= 550,
        "title": 50 <= len(t) <= 60,
        "desc": 150 <= len(d) <= 160,
        "faqs": len(s.select("div.faq")) == 4,
        "rel": len(rel) == 5 and len(set(rel)) == 5 and all(
            (u or "").lstrip("/") not in srcs and os.path.exists(os.path.join(root, (u or "").lstrip("/")))
            for u in rel),
        "img": len(imgs) == 1 and os.path.exists(os.path.join(root, imgs[0].get("src", ""))),
    }
    score = sum(ok[k] for k in ["words", "title", "desc", "faqs", "rel", "img"])
    rows.append((f, score, 6, ok))

full = [r for r in rows if r[1] == r[2]]
thin_words = [r for r in rows if not r[3]["words"]]
print("live pages:", len(rows))
print("full standard:", len(full))
print("under 550 words:", len(thin_words))
print("fail reasons:", {k: sum(1 for r in rows if not r[3].get(k, True)) for k in ["words", "title", "desc", "faqs", "rel", "img"]})
print("thinnest:")
for f, score, total, ok in sorted(rows, key=lambda r: (r[3]["words"] if "words" in r[3] else 0))[:0]:
    pass
words = {}
for f, score, total, ok in rows:
    pass
# recompute word counts for the thinnest list
out = []
for f, score, total, ok in rows:
    raw = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    s = BeautifulSoup(raw, "html.parser")
    out.append((len(s.get_text(" ", strip=True).split()), f))
out.sort()
for w, f in out[:45]:
    print(f"{w:4d}  {f}")