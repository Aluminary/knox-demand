import json, re
from bs4 import BeautifulSoup

for p in ("page01-afford.html", "page100_exterior-exterior-repair-cost.html", "index.html"):
    raw = open(p, encoding="utf-8", errors="ignore").read()
    s = BeautifulSoup(raw, "html.parser")
    types = []
    for sc in s.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            o = json.loads(sc.string or sc.get_text() or "")
        except Exception:
            continue
        stack = [o]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                t = x.get("@type")
                if isinstance(t, str):
                    types.append(t)
                elif isinstance(t, list):
                    types.extend(t)
                for v in x.values():
                    if isinstance(v, (dict, list)):
                        stack.append(v)
            elif isinstance(x, list):
                stack.extend(x)
    print(p, "types:", sorted(set(types)))
    print("  canonical:", bool(s.find("link", attrs={"rel": "canonical"})))
    print("  meta robots:", s.find("meta", attrs={"name": "robots"}).get("content") if s.find("meta", attrs={"name": "robots"}) else None)
    print("  meta desc:", bool(s.find("meta", attrs={"name": "description"})))
