import os
import sys
from bs4 import BeautifulSoup

root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content")
for f in sys.argv[1:]:
    p = os.path.join(root, f)
    s = BeautifulSoup(open(p, encoding="utf-8").read(), "html.parser")
    print("=====", f)
    for tag in s.find_all(["p", "li", "td", "th"]):
        txt = tag.get_text(" ", strip=True)
        if txt and len(txt) > 40:
            print("-", txt[:400])
    print()
