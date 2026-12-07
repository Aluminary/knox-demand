import requests, re, json
from bs4 import BeautifulSoup
BASE = "https://knox-demand.pages.dev"
for p in ["/", "/page04-hvac-filter", "/about", "/search", "/sitemap.xml", "/robots.txt", "/search-index.json"]:
    try:
        r = requests.get(BASE + p, timeout=30, allow_redirects=True, headers={"User-Agent": "Mozilla/5.0"})
        ct = r.headers.get("content-type", "")
        if "json" in ct:
            try:
                d = r.json()
                n = len(d.get("pages", d)) if isinstance(d, dict) or isinstance(d, list) else None
                print(f"{p:<24} {r.status_code} {ct[:30]:<32} entries={n} x-robots={r.headers.get('x-robots-tag','')!r}")
                continue
            except Exception:
                pass
        soup = BeautifulSoup(r.text, "html.parser")
        title = soup.title.get_text(strip=True) if soup.title else ""
        h1 = soup.find("h1").get_text(" ", strip=True)[:60] if soup.find("h1") else ""
        print(f"{p:<24} {r.status_code} {ct[:35]:<37} len={len(r.text):<6} x-robots={r.headers.get('x-robots-tag','')!r} title={title[:60]!r} h1={h1!r}")
    except Exception as e:
        print(p, "ERR", e)