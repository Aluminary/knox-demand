import requests, re, os
from bs4 import BeautifulSoup
BASE = "https://5cd66aa1.knox-demand.pages.dev"
r = requests.get(BASE + "/", timeout=30)
print("status", r.status_code, "len", len(r.content))
soup = BeautifulSoup(r.text, "html.parser")
links = []
for a in soup.find_all("a", href=True):
    h = a["href"]
    if h.startswith("/") or BASE in h:
        links.append(h.split("?")[0].split("#")[0])
from collections import Counter
c = Counter(links)
print("internal links:", len(links), "unique:", len(c))
for h, n in c.most_common(40):
    print(f"{n:4d}  {h}")
