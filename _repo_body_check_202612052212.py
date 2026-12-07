import os, re
from bs4 import BeautifulSoup

for f in ["content/page23_hvac-furnace-repair.html", "content/page25_hvac-boiler-repair.html",
          "content/page01-afford.html", "content/page20-toddler-bed.html", "content/page100_home-repair-home-repairs.html"]:
    if os.path.exists(f):
        s = BeautifulSoup(open(f, encoding="utf-8", errors="ignore").read(), "html.parser")
        for t in s(["script", "style"]):
            t.decompose()
        body = re.sub(r"\s+", " ", s.get_text(" ", strip=True))
        print(f, len(body), "|", (s.title.get_text(strip=True)[:90] if s.title else ""))
    else:
        print(f, "MISSING")