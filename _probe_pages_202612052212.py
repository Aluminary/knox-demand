import requests, os
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for p in ["/page01-afford.html", "/page18.html", "/page20-toddler-bed.html", "/search.html", "/about.html"]:
    try:
        r = requests.get(BASE + p, timeout=30)
        s = BeautifulSoup(r.text, "html.parser")
        print(p, r.status_code, len(r.text), "TITLE:", s.title.get_text(strip=True) if s.title else None)
        print("  meta:", [(m.get("name"), len(m.get("content") or "")) for m in s.find_all("meta") if (m.get("name") or "").lower() == "description"])
        print("  h1:", [h.get_text(" ", strip=True) for h in s.find_all("h1")])
    except Exception as e:
        print(p, "ERR", e)

print("\ncontent files page18-ish:")
for f in sorted(os.listdir("content")):
    if "page18" in f or "page20" in f:
        print(f, os.path.getsize("content/" + f))