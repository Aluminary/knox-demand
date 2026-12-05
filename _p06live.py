import re
from bs4 import BeautifulSoup
import requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for slug in ("page06-electrical.html", "page08-electrical.html"):
    r = requests.get(BASE + "/" + slug, timeout=25, allow_redirects=True)
    s = BeautifulSoup(r.text, "html.parser")
    for t in s(["script", "style", "nav", "footer", "header"]):
        t.decompose()
    text = re.sub(r"\s+", " ", s.get_text(" ", strip=True))
    print("=" * 70)
    print(slug, "http", r.status_code, "final", r.url.replace(BASE, ""))
    print("title:", s.title.get_text(strip=True) if s.title else None)
    print("visible words:", len(text.split()))
    print(text[:700])
