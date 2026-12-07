import json, os, re, requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(u):
    r = requests.get(BASE + u, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
    s = BeautifulSoup(r.text, "html.parser")
    return r, s

r, s = get("/")
print("HOME", r.status_code, len(r.text))
print("title:", s.title.get_text(strip=True) if s.title else None)
print("canonical:", [m.get("href") for m in s.find_all("link", rel="canonical")])
print("h1:", [h.get_text(" ", strip=True) for h in s.find_all("h1")])
links = [a.get("href") for a in s.find_all("a", href=True)]
print("link sample:", links[:30])
print("internal page links:", len([l for l in links if re.search(r"page\d", l)]))

for p in ["/page01-afford.html", "/content/page01-afford.html", "/page100_exterior-exterior-repair-cost.html",
          "/page100_appliances-appliance-repairs-near-me.html", "/page08-electrical.html",
          "/page500-story-home-journey.html", "/search.html"]:
    try:
        r2, s2 = get(p)
        t = s2.title.get_text(strip=True) if s2.title else ""
        h1 = s2.find("h1").get_text(" ", strip=True) if s2.find("h1") else ""
        print(f"{p:<55} {r2.status_code} {len(r2.text):>6} | {t[:90]} | H1: {h1[:60]}")
    except Exception as e:
        print(p, "ERR", e)

# local compare
for f in ["page01-afford.html", "page100_exterior-exterior-repair-cost.html", "page08-electrical.html",
          "page500-story-home-journey.html"]:
    for loc in ["content/" + f, f]:
        if os.path.exists(loc):
            txt = open(loc, encoding="utf-8", errors="ignore").read()
            soup = BeautifulSoup(txt, "html.parser")
            print("LOCAL", loc, len(txt), "|", (soup.title.get_text(strip=True)[:80] if soup.title else ""))