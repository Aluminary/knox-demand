import json, os, re

with open("content/search_index_slugs.txt") as f:
    slugs = [l.strip() for l in f if l.strip()]
print("search index slugs:", len(slugs))

# local html files
local_files = []
for root, dirs, files in os.walk("content"):
    for fn in files:
        if fn.endswith(".html"):
            local_files.append(fn)
print("local html files:", len(local_files))

local_set = set(local_files)
index_set = set(slugs)
missing_from_index = local_set - index_set
extra_in_index = index_set - local_set
print("local files NOT in index:", sorted(missing_from_index))
print("index slugs NOT in local:", sorted(extra_in_index))
