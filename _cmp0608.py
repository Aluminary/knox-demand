import re, difflib
from bs4 import BeautifulSoup

def txt(p):
    s = BeautifulSoup(open(p, encoding="utf-8", errors="ignore").read(), "html.parser")
    for t in s(["script", "style"]):
        t.decompose()
    return re.sub(r"\s+", " ", s.get_text(" ", strip=True)).lower()

a = txt("page06-electrical.html")
b = txt("page08-electrical.html")
print("page06 words", len(a.split()), "page08 words", len(b.split()))
print("equal:", a == b)
print("similarity:", round(difflib.SequenceMatcher(None, a, b).ratio(), 3))

for p in ("page06-electrical.html", "page08-electrical.html"):
    raw = open(p, encoding="utf-8", errors="ignore").read(4000)
    m = re.search(r'<meta[^>]*name="description"[^>]*>', raw)
    print(p, "meta tag:", (m.group(0)[:140] if m else "NONE"))
    print(p, "broken:", bool(re.search(r'name="description"\s+content=', raw[:4000])) and not m)
