import requests, re
from bs4 import BeautifulSoup
BASE = "https://5cd66aa1.knox-demand.pages.dev"
paths = ["/about", "/about.html", "/privacy", "/privacy.html", "/glossary", "/browse",
         "/page08-electrical", "/page500-story-home-journey", "/page501-story-home-fixes-planting",
         "/search", "/sitemap.xml", "/robots.txt", "/style.css", "/definitely-not-real-xyz"]
for u in paths:
    try:
        r = requests.get(BASE + u, timeout=20, allow_redirects=True,
                         headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(r.text, "html.parser")
        title = soup.title.get_text(strip=True) if soup.title else ""
        h1 = soup.find("h1").get_text(" ", strip=True)[:70] if soup.find("h1") else ""
        ct = r.headers.get("content-type", "")
        print(f"{u:<42} {r.status_code} {r.headers.get('x-robots-tag',''):<10} {ct[:35]:<36} len={len(r.text):<6} title={title[:60]!r} h1={h1!r}")
    except Exception as e:
        print(u, "ERR", e)