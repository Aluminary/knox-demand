import re, json, urllib.request
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")

for p in ["/page06-electrical.html", "/page19-bed-bug-bites.html", "/page20-toddler-bed.html", "/page50_hvac-hvac-maintenance.html", "/page99_repair-service-repair-services.html"]:
    try:
        html = get(p)
    except Exception as e:
        print(p, "ERR", e)
        continue
    print("\n=====", p, "len", len(html))
    soup = BeautifulSoup(html, "html.parser")
    print("TITLE:", soup.title.get_text().strip() if soup.title else None)
    metas = soup.find_all("meta", attrs={"name": "description"})
    print("META:", (metas[0].get("content")[:200] if metas and metas[0].get("content") else None))
    h1s = [h.get_text(" ", strip=True) for h in soup.find_all("h1")]
    print("H1:", h1s)
    for i, b in enumerate(soup.find_all("script", attrs={"type": "application/ld+json"})):
        raw = b.string or b.get_text() or ""
        print(f"-- LD {i} ({len(raw)} chars) --")
        print(raw[:1200])
        if "https://https://" in raw or "pages.dev.pages.dev" in raw:
            print("!!! BAD HOST OCCURRENCE:", raw.count("https://https://"), raw.count("pages.dev.pages.dev"))