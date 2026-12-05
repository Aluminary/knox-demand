import os, json, urllib.request
root = "."
local_pages = sorted(f for f in os.listdir(root) if f.endswith(".html"))
print("local html count:", len(local_pages))
print("sample:", local_pages[:8], "...", local_pages[-5:])

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
d = json.load(urllib.request.urlopen(req, timeout=60))
slugs = [p.get("slug") for p in d.get("pages", [])]
print("index count:", len(slugs), "unique:", len(set(slugs)))
sset = set(slugs)
missing = [s for s in local_pages if s not in sset]
extra = [s for s in slugs if s not in set(local_pages)]
print("local not in index:", len(missing))
print(missing[:80])
print("index not local:", len(extra), extra[:20])
# categorize extras
print("extras with page1xx:", [s for s in extra if s.startswith("page1")][:20])
print("extras page100:", [s for s in missing if s.startswith("page100")][:20])