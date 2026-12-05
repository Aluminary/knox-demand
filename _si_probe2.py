import json

d = json.load(open("search-index.json", encoding="utf-8"))
pages = d["pages"]
print("index pages:", len(pages))
print("unique slugs:", len({p["slug"] for p in pages}))
print("first 3:", [p["slug"] for p in pages[:3]])
print("last 3:", [p["slug"] for p in pages[-3:]])
