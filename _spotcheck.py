import json, re
from urllib.request import Request, urlopen

BASE = "https://5cd66aa1.knox-demand.pages.dev"


def probe(path):
    try:
        req = Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(req, timeout=20) as r:
            h = r.read(400000).decode("utf-8", "replace")
            code = r.status
            final = r.geturl()
    except Exception as e:
        return path, "ERR", "", str(e)[:60]
    m = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    t = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    return path, code, final, t


tests = [
    "/page100_exterior-exterior-repair-cost",
    "/page101_interior-interior-repair",
    "/page113_foundation-foundation-repair",
    "/page123_painting-painting-repair",
    "/page500-story-home-journey",
    "/page501-story-home-fixes-planting",
    "/page08-electrical",
    "/about",
    "/glossary",
    "/search",
    "/page01-afford.html",
    "/page06-electrical.html",
]
for p in tests:
    print(probe(p))

print("\n=== does repo page100 file exist? ===")
import os
for f in ["page100_exterior-exterior-repair-cost.html", "page113_foundation-foundation-repair.html",
          "page08-electrical.html", "about.html", "glossary.html", "search.html"]:
    print(f, os.path.exists(f), os.path.exists(os.path.join("content", f)))