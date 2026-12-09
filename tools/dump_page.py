import os
import sys

from bs4 import BeautifulSoup

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content")
MAX = int(os.environ.get("MAX", "1200"))
for f in sys.argv[1:]:
    path = f if os.path.isabs(f) else os.path.join(D, f)
    if not os.path.exists(path):
        print("MISSING", f)
        continue
    s = BeautifulSoup(open(path, encoding="utf-8", errors="ignore").read(), "html.parser")
    print("=" * 20, f, "=" * 20)
    for el in s.find_all(["h1", "h2", "h3", "p", "li", "td", "th"]):
        t = el.get_text(" ", strip=True)
        if not t:
            continue
        tag = el.name.upper()
        if tag in ("LI",):
            t = "- " + t
        print(f"[{tag}] {t[:MAX]}")