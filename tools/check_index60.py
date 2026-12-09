import json

idx = json.load(open("content/search-index.json", encoding="utf-8"))
by = {p["slug"]: p for p in idx["pages"]}
for f in ["page58_hvac-garage-repair.html", "page34_fireplace-fireplace-repair.html",
          "page204_jewelry-jewelry-repair.html"]:
    e = by.get(f)
    print(f, "|", (e or {}).get("title", "MISSING"), "|", len((e or {}).get("description", "")))
print("index size:", len(idx["pages"]))
