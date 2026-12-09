import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bs4 import BeautifulSoup

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content")
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 550
rows = []
for f in sorted(os.listdir(D)):
    if not (f.endswith(".html") and f.startswith("page")):
        continue
    s = BeautifulSoup(open(os.path.join(D, f), encoding="utf-8", errors="ignore").read(), "html.parser")
    rows.append((len(s.get_text(" ", strip=True).split()), f))
rows.sort()
print("page pages:", len(rows))
print("under %d:" % LIMIT, sum(1 for w, _ in rows if w < LIMIT))
for w, f in rows[:30]:
    print(w, f)