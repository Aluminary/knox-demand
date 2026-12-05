import re, urllib.request, json
BASE = "https://5cd66aa1.knox-demand.pages.dev"
for slug in ["page01-afford.html", "page04-hvac-filter.html", "page08-electrical.html", "page19-bed-bug-bites.html"]:
    try:
        req = urllib.request.Request(BASE + "/" + slug, headers={"User-Agent": "Mozilla/5.0 audit"})
        b = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    except Exception as e:
        print(slug, "ERR", e); continue
    print("=====", slug, "len", len(b))
    for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', b, re.S | re.I):
        print(m.group(1).strip()[:1200])
        print("---")