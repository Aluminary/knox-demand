import json, requests, os

BASE = "https://5cd66aa1.knox-demand.pages.dev"

live = requests.get(BASE + "/search-index.json", timeout=60, headers={"User-Agent": "Mozilla/5.0"}).json()
lpages = live.get("pages", [])
ls = [p.get("slug") for p in lpages]
print("live SI pages:", len(lpages), "unique:", len(set(ls)))
print("sample:", ls[:5], "...", ls[-5:])

local = json.load(open("search-index.json", encoding="utf-8-sig"))
ls2 = [p["slug"] for p in local["pages"]]
print("local SI pages:", len(ls2), "unique:", len(set(ls2)))
print("live-local diffs:", sorted(set(ls) ^ set(ls2))[:20])

for s in ["page01-afford.html", "page08-electrical.html", "page500-story-home-journey.html",
          "page100_exterior-exterior-repair-cost.html", "page100_appliances-appliance-repairs-near-me.html",
          "about.html", "search.html"]:
    print(s, "in live SI:", s in ls, " in local SI:", s in ls2)

# live content dir? 
for u in ["/search-index.json", "/content/search-index.json"]:
    r = requests.get(BASE + u, timeout=30)
    print(u, r.status_code, r.headers.get("content-type"), len(r.content))