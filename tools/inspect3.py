import os
import sys
from bs4 import BeautifulSoup

root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content")
files = sys.argv[1:]
for f in files:
    p = os.path.join(root, f)
    if not os.path.exists(p):
        print("MISSING", f)
        continue
    s = BeautifulSoup(open(p, encoding="utf-8").read(), "html.parser")
    print("===", f)
    print("TITLE:", s.title.get_text()[:140])
    print("H1:", s.find("h1").get_text()[:140])
    print("H2s:", [h.get_text()[:90] for h in s.find_all("h2")][:18])
    print("words:", len(s.get_text(" ", strip=True).split()))
    print("imgs:", [i.get("src") for i in s.find_all("img")])
    print()
