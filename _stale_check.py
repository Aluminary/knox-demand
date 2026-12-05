import json
from bs4 import BeautifulSoup

idx = {p["slug"]: p for p in json.load(open("search-index.json", encoding="utf-8"))["pages"]}
p = idx.get("page01-afford.html")
print("index page01 description:", p["description"][:200] if p else None)

raw = open("page01-afford.html", encoding="utf-8", errors="ignore").read()
s = BeautifulSoup(raw, "html.parser")
m = s.find("meta", attrs={"name": "description"})
print("local page01 meta:", m["content"][:200] if m else None)

import requests
r = requests.get("https://5cd66aa1.knox-demand.pages.dev/page01-afford.html", timeout=25, allow_redirects=True)
s2 = BeautifulSoup(r.text, "html.parser")
m2 = s2.find("meta", attrs={"name": "description"})
print("live page01 meta:", (m2["content"][:200] if m2 else "NONE (broken tag)"))
print("live title:", s2.title.get_text(strip=True) if s2.title else None)
print("local title:", s.title.get_text(strip=True) if s.title else None)
