import requests, re, json
from bs4 import BeautifulSoup
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"}
r=requests.get("https://5cd66aa1.knox-demand.pages.dev/page01-afford.html",timeout=30,headers=UA)
print(r.status_code, len(r.text), r.url)
soup=BeautifulSoup(r.text,"html.parser")
print("title:", soup.title.get_text() if soup.title else None)
ms=[m for m in soup.find_all("meta", attrs={"name": re.compile("^description$", re.I)}) if m.get("content")]
print("meta count:", len(ms))
print("raw metas:", soup.find_all("meta")[:6])
print("h1:", len(soup.find_all("h1")))
blocks=soup.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()})
print("blocks:", len(blocks))
