#!/usr/bin/env python3
"""Check extensionless variants of the 13 fallback pages, and live search-index coverage."""
import json
import urllib.error
import urllib.request
from urllib.parse import urljoin

BASE = "https://5cd66aa1.knox-demand.pages.dev"


class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


op = urllib.request.build_opener(NR)


def get(path):
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
        with op.open(req, timeout=25) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return "ERR", str(e)


def title(h):
    import re
    m = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


for p in ["about", "browse", "glossary", "page08-electrical", "page500-story-home-journey",
          "page501-story-home-fixes-planting", "live_home", "live_p01", "dummy_check",
          "search", "index"]:
    a, ha = get("/" + p + ".html")
    b, hb = get("/" + p)
    print(f"{p:<40} .html:{a} {title(ha)[:55]!r:<60} noext:{b} {title(hb)[:55]!r}")

print("\n=== live search-index ===")
st, body = get("/search-index.json")
d = json.loads(body)
pages = d.get("pages", d) if isinstance(d, dict) else d
print("status:", st, "entries:", len(pages))
slugs = {p.get("slug") for p in pages}
print("unique:", len(slugs))
print("sample:", sorted(slugs)[:5])
print("has index.html:", "index.html" in slugs, "has / (root):", "" in slugs or "/" in slugs)
print("has search.html:", "search.html" in slugs)
print("has about.html:", "about.html" in slugs)
print("has glossary.html:", "glossary.html" in slugs)
print("has page01-afford.html:", "page01-afford.html" in slugs)
print("has page01-afford (noext):", "page01-afford" in slugs)
print("last 5:", sorted(slugs)[-5:])