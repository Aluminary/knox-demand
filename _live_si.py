import json, urllib.request, os

url = "https://5cd66aa1.knox-demand.pages.dev/search-index.json"
try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.load(urllib.request.urlopen(req, timeout=60))
    pages = data["pages"]
    print("live search-index entries:", len(pages))
    print("first:", pages[0]["slug"], "| last:", pages[-1]["slug"])
    json.dump(pages, open("/tmp/live_slugs.json", "w"))
    # sample titles
    for p in pages[:3]:
        print("sample:", p.get("slug"), "|", p.get("title"))
except Exception as e:
    print("ERROR:", type(e).__name__, e)