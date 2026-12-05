import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 SEO-Audit/1.0"}
tests = ["/about", "/glossary", "/page08-electrical", "/page500-story-home-journey.html.html",
         "/page501-story-home-fixes-planting.html.html", "/search", "/sitemap_index.xml",
         "/sitemap-index.xml", "/nope.html", "/page01-afford"]
for p in tests:
    r = requests.get(BASE + p, timeout=30, allow_redirects=True, headers=UA)
    soup = BeautifulSoup(r.text, "html.parser")
    t = soup.find("title")
    h1 = soup.find("h1")
    print(p, "->", r.status_code, r.url.replace(BASE, "") or "/", len(r.content),
          "|", (t.get_text(" ", strip=True) if t else "NONE")[:80],
          "| H1:", (h1.get_text(" ", strip=True)[:60] if h1 else "NONE"))

r = requests.get(BASE + "/", timeout=30, headers=UA)
soup = BeautifulSoup(r.text, "html.parser")
links = []
for a in soup.find_all("a", href=True):
    href = a["href"]
    if any(k in href.lower() for k in ["about", "glossary", "search", "story"]):
        links.append((href, a.get_text(" ", strip=True)[:50]))
print("\nRelevant homepage links:")
for x in links[:30]:
    print("  ", x)
print("count:", len(links))