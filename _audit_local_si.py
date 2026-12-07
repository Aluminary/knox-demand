import json, os
local_path="search-index.json"
data=json.load(open(local_path,encoding="utf-8"))
pages=data.get("pages",data) if isinstance(data,dict) else data
print("local SI entries",len(pages))
print("local keys",list(pages[0].keys()))
slugs={p["slug"] for p in pages}
for s in ["page19-bed-bug-bites.html","page19-garden-bed.html","page20-toddler-bed.html","about.html","page08-electrical.html","page500-story-home-journey.html","page501-story-home-fixes-planting.html","search.html"]:
    print(s, "IN LOCAL SI" if s in slugs else "NOT IN LOCAL SI")
    for p in pages:
        if p["slug"]==s:
            print("   ", repr(p.get("title")))
            break
print("\nlocal first/last", pages[0]["slug"], pages[-1]["slug"])
