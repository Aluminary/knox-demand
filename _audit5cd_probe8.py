import json, os, re, urllib.request
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def ld_types(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode("utf-8", "replace")
    s = BeautifulSoup(html, "html.parser")
    out = []
    for b in s.find_all("script", attrs={"type": lambda v: v and "ld+json" in v.lower()}):
        try:
            d = json.loads(b.string or b.get_text() or "")
        except Exception as e:
            out.append(("INVALID", str(e)))
            continue
        def walk(x):
            if isinstance(x, dict):
                if "@type" in x:
                    out.append(x["@type"])
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(d)
    return out

for p in ["/page01-afford", "/page04-hvac-filter", "/page08-electrical", "/search", "/"]:
    print(p, ld_types(p))
