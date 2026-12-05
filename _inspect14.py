import requests, re
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for slug in ["page18-winterize", "page19-bed-bug-bites", "page21-mattress", "page04-hvac-filter"]:
    r = requests.get(BASE + "/" + slug, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(r.text, "html.parser")
    canon = soup.find("link", attrs={"rel": "canonical"})
    og = soup.find("meta", attrs={"property": "og:url"})
    desc = soup.find("meta", attrs={"name": "description"})
    print("\n", slug, "bytes", len(r.content))
    print("  canonical:", canon["href"] if canon and canon.get("href") else "NONE")
    print("  og:url:", og["content"] if og and og.get("content") else "NONE")
    print("  meta desc:", len(desc["content"]) if desc and desc.get("content") else 0)
    print("  h1:", soup.find("h1").get_text(" ", strip=True)[:100] if soup.find("h1") else "NONE")