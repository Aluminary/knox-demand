import json, re, urllib.request
from urllib.parse import urljoin, urlparse, unquote
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", "replace")

st, home = get("/")
print("HOME", st, len(home))
soup = BeautifulSoup(home, "html.parser")
links = []
for a in soup.find_all("a", href=True):
    u = urljoin(BASE + "/", a["href"])
    p = urlparse(u)
    if p.netloc.endswith("knox-demand.pages.dev"):
        path = p.path
        if not path.endswith(".html"):
            path = path.rstrip("/") + ".html" if path != "/" else "/index.html"
        links.append(path)
print("internal links:", len(links), "unique:", len(set(links)))
from collections import Counter
c = Counter(links)
print("top:", c.most_common(20))
print("non-page links:", sorted({l for l in links if not re.match(r"^/page\d+", l)})[:50])

# nav/footer-ish text around links
print("\nhtml len", len(home))
print("has about link:", any("about" in l for l in links))
print("has glossary:", any("glossary" in l for l in links))
print("has browse:", any("browse" in l for l in links))
print("has privacy:", any("privacy" in l for l in links))