import json, urllib.request

url = "https://5cd66aa1.knox-demand.pages.dev/search-index.json"
with urllib.request.urlopen(url) as r:
    data = json.load(r)

pages = data["pages"]
print("Total slugs in search-index.json:", len(pages))
for p in pages[:5]:
    print(p["id"], p["slug"])
print("...")
for p in pages[-3:]:
    print(p["id"], p["slug"])
