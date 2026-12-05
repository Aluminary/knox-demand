import os, json, urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://5cd66aa1.knox-demand.pages.dev"

# local pages
local_dir = "knoxdemand"
local_pages = sorted(f for f in os.listdir(local_dir) if f.endswith(".html"))
print("local html count:", len(local_pages))
print("index.html in local:", "index.html" in local_pages)

# search index
req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
si = json.load(urllib.request.urlopen(req, timeout=60))
pages = si.get("pages", [])
slugs = [p.get("slug") for p in pages]
print("index count:", len(pages))
print("index unique slugs:", len(set(slugs)))
print("index index.html present:", "index.html" in set(slugs))
missing = [s for s in local_pages if s not in set(slugs)]
print("local pages missing from index:", len(missing))
print(missing[:50])
extra = [s for s in slugs if s not in set(local_pages)]
print("index slugs not local:", len(extra))
print(extra[:50])