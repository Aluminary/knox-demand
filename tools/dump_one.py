import re, sys, os
from bs4 import BeautifulSoup

root = "content"
for fn in sys.argv[1:]:
    path = os.path.join(root, fn)
    raw = open(path, encoding="utf-8").read()
    s = BeautifulSoup(raw, "html.parser")
    words = len(s.get_text(" ", strip=True).split())
    t = s.title.get_text(strip=True) if s.title else ""
    dm = s.find("meta", attrs={"name": "description"})
    d = dm.get("content", "") if dm else ""
    img = s.find("img")
    can = re.findall(r'rel="canonical" href="([^"]+)"', raw)
    print("=" * 70)
    print(fn, "| words:", words, "| title:", len(t))
    print("TITLE:", t)
    print("DESC:", d)
    print("CANON:", can)
    print("IMG:", img.get("src") if img else None, "|", img.get("alt") if img else None)
    print("FAQ blocks:", len(s.select("div.faq")), "| tables:", len(s.find_all("table")), "| tr:", len(s.find_all("tr")))
    print("RELATED:", [a.get("href") for a in s.select("div.related ul li a")])
    txt = s.get_text("\n", strip=True)
    # drop header/footer boilerplate
    print("-" * 70)
    print(txt[:2500])