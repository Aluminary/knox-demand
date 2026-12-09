import os
import sys
from bs4 import BeautifulSoup

root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content")
for f in sys.argv[1:]:
    p = os.path.join(root, f)
    if not os.path.exists(p):
        print("MISSING", f)
        continue
    s = BeautifulSoup(open(p, encoding="utf-8").read(), "html.parser")
    print(f"{len(s.get_text(' ', strip=True).split()):4d} {f} | {s.title.get_text()[:80]}")
