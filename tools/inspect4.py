import os
import sys
from bs4 import BeautifulSoup

root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content")
for f in sys.argv[1:]:
    p = os.path.join(root, f)
    s = BeautifulSoup(open(p, encoding="utf-8").read(), "html.parser")
    print("=====", f)
    for h in s.find_all(["h1", "h2", "h3"]):
        print(f"<{h.name}> {h.get_text()[:100]}")
    for tbl in s.find_all("table"):
        print("TABLE:")
        for tr in tbl.find_all("tr"):
            print(" | ".join(td.get_text(" ", strip=True)[:60] for td in tr.find_all(["th", "td"])))
    print()
