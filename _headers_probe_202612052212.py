import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for p in ["/", "/page01-afford.html", "/page100_appliances-appliance-repairs-near-me.html",
          "/sitemap.xml", "/robots.txt", "/search.html"]:
    r = requests.get(BASE + p, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
    s = BeautifulSoup(r.text, "html.parser")
    print("=" * 80)
    print(p, r.status_code, len(r.content), r.headers.get("content-type"))
    print("x-robots-tag:", r.headers.get("x-robots-tag"))
    print("canonical:", [l.get("href") for l in s.find_all("link", rel="canonical")])
    print("robots meta:", [ (m.get("name"), m.get("content")) for m in s.find_all("meta") if (m.get("name") or "").lower() in ("robots","googlebot")])
    print("title:", s.title.get_text(strip=True) if s.title else None)
    print("body start:", r.text[:120].replace("\n", " "))
    print("is xml:", r.text.lstrip().startswith("<?xml") or "<urlset" in r.text[:500])