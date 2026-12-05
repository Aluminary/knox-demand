import requests, re, json
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
r = requests.get(BASE + "/search", timeout=30, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(r.text, "html.parser")
print("status", r.status_code, "bytes", len(r.content))
t = soup.find("title")
m = soup.find("meta", attrs={"name": "description"})
print("title:", t.get_text(" ", strip=True) if t else "NONE")
print("meta len:", len(m.get("content", "")) if m and m.get("content") else 0)
print("meta:", (m.get("content", "")[:200] if m else "NONE"))
h1s = [h.get_text(" ", strip=True) for h in soup.find_all("h1")]
print("h1 count:", len(h1s), h1s)
print("h2 count:", len(soup.find_all("h2")))
ld = []
for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
    raw = s.string or s.get_text() or ""
    try:
        o = json.loads(raw)
        ld.append(o)
    except Exception as e:
        print("bad ld", e)
print("ld blocks:", len(ld))
print(json.dumps(ld, indent=1)[:2000])