import os, re, sys
from bs4 import BeautifulSoup

root = "content"
files = sys.argv[1:] or [
    "page76_clothing-clothing-repair-guide.html",
    "page98_fabric-fabric-repair-cost.html",
    "page16-pipe.html",
    "page122_deck-deck-repair.html",
    "page58_hvac-garage-repair.html",
    "page144_footwear-footwear-repair.html",
]

for f in files:
    p = os.path.join(root, f)
    raw = open(p, encoding="utf-8").read()
    s = BeautifulSoup(raw, "html.parser")
    print("=" * 70)
    print(f, len(s.get_text(" ", strip=True).split()), "words")
    print("title:", (s.title.get_text() if s.title else "")[:80])
    dm = s.find("meta", attrs={"name": "description"})
    print("desc:", (dm.get("content") if dm else "")[:200])
    print("canonical:", re.findall(r'rel="canonical" href="([^"]+)"', raw)[:1])
    print("images:", [(i.get("src"), (i.get("alt") or "")[:40]) for i in s.find_all("img")])
    print("faqs:", len(s.select("div.faq")), "related:", len(s.select("div.related ul li a")),
          "tables:", len(s.find_all("tr")), "h2:", len(s.find_all("h2")),
          "h3:", len(s.find_all("h3")))
    # headings and first paragraphs of body
    body = s.find("main")
    if body:
        for h in body.find_all(["h2", "h3"], limit=12):
            txt = h.get_text(" ", strip=True)
            if txt:
                print("  ", h.name, ":", txt[:90])