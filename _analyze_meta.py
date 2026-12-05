import json, re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0"}
def get(p):
    r = urllib.request.urlopen(urllib.request.Request(BASE + "/" + p, headers=UA), timeout=30)
    return r.read().decode("utf-8", "replace")

si = json.load(open("search-index.json", encoding="utf-8"))["pages"]
by = {p["slug"]: p for p in si}
for slug in ["page23_hvac-furnace-repair.html", "page01-afford.html", "page02-preapproval.html", "page04-hvac-filter.html", "index.html"]:
    h = get(slug)
    m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', h, re.I | re.S)
    raw = re.search(r'name="description"\s+content="([^"]*)"', h, re.I | re.S)
    print("\n===", slug)
    print(" SI title:", by.get(slug, {}).get("title"))
    print(" SI desc :", (by.get(slug, {}).get("description") or "")[:200])
    print(" live meta:", (m.group(1) if m else None)[:200] if m else None)
    print(" raw name=desc found:", bool(raw))
    if raw and not m:
        print(" RAW:", raw.group(0)[:300])