import re, urllib.request
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def head(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
    try:
        r = urllib.request.urlopen(req, timeout=30)
        body = r.read().decode("utf-8", "replace")
        return dict(r.headers), body
    except Exception as e:
        return {"ERR": str(e)}, ""

for p in ["/", "/page01-afford", "/page04-hvac-filter"]:
    h, body = head(p)
    print("\n===", p, "===")
    for k in ["HTTP", "server", "cf-ray", "x-robots-tag", "content-type", "location"]:
        if k in h:
            print(k, ":", h[k])
    s = BeautifulSoup(body, "html.parser")
    print("title:", s.title.get_text(strip=True) if s.title else "")
    print("meta description:", (s.find("meta", attrs={"name": "description"}) or {}).get("content") if s.find("meta", attrs={"name": "description"}) else None)
    print("og:description:", (s.find("meta", attrs={"property": "og:description"}) or {}).get("content") if s.find("meta", attrs={"property": "og:description"}) else None)
    print("canonical:", (s.find("link", attrs={"rel": "canonical"}) or {}).get("href") if s.find("link", attrs={"rel": "canonical"}) else None)
