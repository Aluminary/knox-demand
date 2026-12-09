import os
from bs4 import BeautifulSoup

root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content")
rows = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html"):
        continue
    try:
        s = BeautifulSoup(open(os.path.join(root, f), encoding="utf-8").read(), "html.parser")
    except Exception:
        continue
    w = len(s.get_text(" ", strip=True).split())
    if w > 900:
        rows.append((w, f, s.title.get_text()[:90]))
for w, f, t in sorted(rows, reverse=True)[:40]:
    print(f"{w:4d} {f} | {t}")
print("total >900:", len(rows))
