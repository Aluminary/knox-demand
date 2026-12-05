import os, re, json
import requests
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
pages = ["about.html", "glossary.html", "search.html", "page08-electrical.html",
         "page500-story-home-journey.html.html", "page501-story-home-fixes-planting.html.html"]
for p in pages:
    url = BASE + "/" + p
    try:
        r = requests.get(url, timeout=30, allow_redirects=True,
                         headers={"User-Agent": "Mozilla/5.0 SEO-Audit/1.0"})
        soup = BeautifulSoup(r.text, "html.parser")
        t = soup.find("title")
        h1 = soup.find("h1")
        print(p, "| HTTP", r.status_code, "| final", r.url.replace(BASE, "") or "/",
              "| bytes", len(r.content))
        print("   title:", (t.get_text(" ", strip=True) if t else "NONE")[:140])
        print("   h1:", (h1.get_text(" ", strip=True) if h1 else "NONE")[:120])
        print("   meta desc:", "YES" if soup.find("meta", attrs={"name": "description"}) else "NO")
        print("   ld types:", end=" ")
        types = []
        for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
            try:
                o = json.loads(s.string or "")
                stack = [o]
                while stack:
                    x = stack.pop()
                    if isinstance(x, dict):
                        tt = x.get("@type")
                        if isinstance(tt, str): types.append(tt)
                        elif isinstance(tt, list): types += tt
                        for v in x.values():
                            if isinstance(v, (dict, list)): stack.append(v)
                    elif isinstance(x, list): stack.extend(x)
            except Exception:
                types.append("INVALID")
        print(", ".join(dict.fromkeys(types)) or "NONE")
    except Exception as e:
        print(p, "ERROR", e)

# homepage links to about/glossary/search
r = requests.get(BASE + "/", timeout=30, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(r.text, "html.parser")
links = {a.get("href") for a in soup.find_all("a", href=True)}
for target in ["about.html", "glossary.html", "search.html", "/about", "/glossary", "/search"]:
    print("homepage link", target, "->", target in links)