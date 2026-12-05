import json, urllib.request

url = "https://5cd66aa1.knox-demand.pages.dev/search-index.json"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
d = json.load(urllib.request.urlopen(req, timeout=60))
pages = d.get("pages", d if isinstance(d, list) else [])
print("total pages:", len(pages))
if isinstance(d, dict):
    print("top keys:", list(d.keys()))
for p in pages[:3]:
    print(p)