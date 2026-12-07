import json, urllib.request

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
si = json.load(urllib.request.urlopen(req, timeout=30))
pages = si.get("pages", si)
for p in pages:
    if p["slug"] in ("page19-bed-bug-bites.html", "page19-garden-bed.html", "page20-toddler-bed.html"):
        print(p["slug"], "|", repr(p.get("title")), "| len", len(p.get("title", "")))