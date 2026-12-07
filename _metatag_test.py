import re, urllib.request

base = "https://5cd66aa1.knox-demand.pages.dev/"
for slug in ["page01-afford.html", "page06-electrical.html", "page12-pests.html", "page04-hvac-filter.html"]:
    html = urllib.request.urlopen(urllib.request.Request(base + slug, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).read().decode("utf-8", "ignore")
    hits = [m.start() for m in re.finditer(r'description', html, re.I)]
    print(f"--- {slug} len={len(html)} description_hits={len(hits)}")
    for h in hits[:3]:
        print("   ...", re.sub(r"\s+", " ", html[max(0, h-90):h+140]))
