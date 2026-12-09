import os, re
from bs4 import BeautifulSoup

root = "content"
skip = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        skip.add(line.split()[0].lstrip("/"))

rows = []
for f in sorted(os.listdir(root)):
    if not f.endswith(".html") or f in skip:
        continue
    raw = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    s = BeautifulSoup(raw, "html.parser")
    rows.append((len(s.get_text(" ", strip=True).split()), f))

rows.sort()
print("live pages:", len(rows))
print("live >=550:", sum(1 for w, _ in rows if w >= 550))
print("live <550:", sum(1 for w, _ in rows if w < 550))
print("\nlive thin:")
for w, f in rows:
    if w < 550:
        print(f"  {w:4d} {f}")
