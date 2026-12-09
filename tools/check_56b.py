import os
from bs4 import BeautifulSoup

root = "content"
srcs = set()
for l in open(os.path.join(root, "_redirects"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        srcs.add(l.split()[0].lstrip("/"))

for f in ["page90_appliances-appliance-repair-checklist.html",
          "page96_appliances-appliance-repair-cost.html",
          "page98_appliances-appliance-repair-services.html"]:
    raw = open(os.path.join(root, f), encoding="utf-8").read()
    s = BeautifulSoup(raw, "html.parser")
    t = s.title.get_text(" ", strip=True) if s.title else ""
    dm = s.find("meta", attrs={"name": "description"})
    d = dm.get("content", "") if dm else ""
    rel = [a.get("href") for a in s.select("div.related ul li a")]
    imgs = s.find_all("img")
    print(f)
    print("  words", len(s.get_text(" ", strip=True).split()))
    print("  title", len(t), "desc", len(d))
    print("  faqs", len(s.select("div.faq")), "rel", len(rel), "unique", len(set(rel)))
    print("  imgs", len(imgs), [i.get("src") for i in imgs])
    print("  rel ok", all((u or "").lstrip("/") not in srcs and os.path.exists(os.path.join(root, (u or "").lstrip("/"))) for u in rel))
    print("  em", "\u2014" in raw)