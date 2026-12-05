import re, urllib.request
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
req = urllib.request.Request(BASE + "/", headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
s = BeautifulSoup(html, "html.parser")
links = [a.get("href") for a in s.find_all("a", href=True)]
print("total links", len(links))
for needle in ["about", "browse", "glossary", "page08", "page500", "page501", "search"]:
    hits = [h for h in links if needle in h.lower()]
    print(needle, "->", hits[:8], "count", len(hits))
print("\nfirst 30 links")
for h in links[:30]:
    print(" ", h)
