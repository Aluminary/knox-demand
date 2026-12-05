import json, urllib.request

def si(dep):
    u = f"https://{dep}.knox-demand.pages.dev/search-index.json"
    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30)
    return {p["slug"] for p in json.load(r)["pages"]}

a = si("5cd66aa1")
b = si("a2d8cfc8")
print("5cd66aa1:", len(a), "a2d8cfc8:", len(b))
print("only in a2d8cfc8 (6?):", sorted(b - a))
print("only in 5cd66aa1:", len(a - b), sorted(a - b)[:20])