import json

d = json.load(open("content/search-index.json", encoding="utf-8"))
for p in d["pages"]:
    if "business" in p["slug"]:
        print(p.get("slug"), "|", (p.get("title") or "")[:80], "|", (p.get("description") or "")[:100])
        break
print("count key:", d.get("count"), "pages:", len(d["pages"]))