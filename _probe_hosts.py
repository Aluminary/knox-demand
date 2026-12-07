import requests, re
from bs4 import BeautifulSoup
hosts = ["5cd66aa1", "a2d8cfc8", "e70725fe"]
for h in hosts:
    print("==", h, "==")
    for p in ["/", "/page04-hvac-filter"]:
        u = f"https://{h}.knox-demand.pages.dev{p}"
        try:
            r = requests.get(u, timeout=20, headers={"User-Agent": "Mozilla/5.0"})
            soup = BeautifulSoup(r.text, "html.parser")
            title = soup.title.get_text(strip=True) if soup.title else ""
            mr = [m.get("content") for m in soup.find_all("meta", attrs={"name": re.compile("^robots$", re.I)})]
            print(f"  {p:<22} {r.status_code} x-robots={r.headers.get('x-robots-tag','')!r} meta-robots={mr} len={len(r.text)} title={title[:50]!r}")
        except Exception as e:
            print("  ", p, "ERR", e)