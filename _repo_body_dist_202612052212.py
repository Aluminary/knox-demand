import os, re
from bs4 import BeautifulSoup

scratch = {"dummy_check.html", "live_home.html", "live_p01.html", "live_p03.html",
           "live_p19.html", "live_page01.html"}
lens = []
for f in os.listdir("content"):
    if not f.endswith(".html") or f in scratch:
        continue
    try:
        s = BeautifulSoup(open("content/" + f, encoding="utf-8", errors="ignore").read(), "html.parser")
        for t in s(["script", "style", "noscript"]):
            t.decompose()
        text = re.sub(r"\s+", " ", s.get_text(" ", strip=True))
        lens.append((len(text), f))
    except Exception:
        pass

lens.sort()
print("content pages:", len(lens))
print("min:", lens[0])
print("max:", lens[-1])
print("median:", lens[len(lens) // 2])
print("<1000:", sum(1 for x, _ in lens if x < 1000))
print("1000-1999:", sum(1 for x, _ in lens if 1000 <= x < 2000))
print("2000+:", sum(1 for x, _ in lens if x >= 2000))
print("avg:", round(sum(x for x, _ in lens) / len(lens)))