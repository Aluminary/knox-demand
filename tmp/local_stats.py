import os
import re
from collections import Counter
from bs4 import BeautifulSoup

rows = []
for f in sorted(os.listdir("content")):
    if not f.endswith(".html"):
        continue
    soup = BeautifulSoup(open("content/" + f, encoding="utf-8", errors="ignore").read(), "html.parser")
    t = soup.title.get_text(strip=True) if soup.title else ""
    metas = [m.get("content") for m in soup.find_all("meta", attrs={"name": re.compile("^description$", re.I)}) if m.get("content")]
    h1 = len(soup.find_all("h1"))
    rows.append((f, len(t), bool(metas), h1))

print("local pages:", len(rows))
print("title dist:", Counter("<50" if n < 50 else "50-60" if n <= 60 else ">60" for _, n, _, _ in rows))
print("missing meta:", sum(1 for _, _, m, _ in rows if not m))
print("no h1:", sum(1 for _, _, _, h in rows if h == 0))
print("multi h1:", sum(1 for _, _, _, h in rows if h > 1))
print("sample titles:")
for f, n, m, h in rows[:10]:
    print(f"  {f:<45} {n:>3} meta={m} h1={h}")