import json, re, urllib.request
from html import unescape

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(slug):
    req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read().decode("utf-8", "replace")
    except Exception as e:
        return ""

for slug in ["page01-afford.html", "page98_stairs-stairs-repair-tips.html", "index.html"]:
    html = get(slug)
    print("=====", slug, len(html))
    for m in re.finditer(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            o = json.loads(m.group(1))
        except Exception:
            print("  INVALID JSON"); continue
        t = o.get("@type")
        if t == "FAQPage":
            me = o.get("mainEntity", [])
            print("  FAQPage questions:", len(me), "sample:", (me[0].get("name", "")[:60] if me else None))
        elif t == "Article":
            print("  Article headline:", str(o.get("headline"))[:70], "| author:", bool(o.get("author")), "| date:", bool(o.get("datePublished")), "| url:", str(o.get("url"))[:80])
        elif t == "Organization":
            print("  Organization name:", o.get("name"), "| url:", o.get("url"))
        else:
            print(" ", t)