import os, re
from bs4 import BeautifulSoup

root = "content"
rows = []
for f in sorted(os.listdir(root)):
    if not f.startswith("page") or not f.endswith(".html"):
        continue
    raw = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    s = BeautifulSoup(raw, "html.parser")
    w = len(s.get_text(" ", strip=True).split())
    rows.append((w, f))

rows.sort()
print("article pages:", len(rows))
print(">=550 words:", sum(1 for w, _ in rows if w >= 550))
print("<550 words:", sum(1 for w, _ in rows if w < 550))
print("\nthin pages:")
for w, f in rows:
    if w < 550:
        print(f"  {w:4d} {f}")
print("\nshort list top 10:")
for w, f in rows[:10]:
    print(f"  {w:4d} {f}")
