import json, os, re
idx = json.load(open('.audit_scratch/search-index.json'))
index_slugs = set(p['slug'] for p in idx['pages'])
local_files = set()
for f in os.listdir('.'):
    if f.endswith('.html'):
        local_files.add(f)
print("local html files:", len(local_files))
print("search-index slugs:", len(index_slugs))
print("in local but NOT in index (file coverage gap):")
for f in sorted(local_files - index_slugs):
    print("   ", f)
print()
print("in index but NOT local (index coverage gap):")
for s in sorted(index_slugs - local_files):
    print("   ", s)
