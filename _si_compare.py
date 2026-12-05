import json, os, re, collections
base = r"C:\Users\Nathans first comput\knox"
d = json.load(open(os.path.join(base, "search-index.json"), encoding="utf-8"))
pages = d["pages"]
slugs = [p["slug"] for p in pages]
print("pages:", len(slugs), "unique:", len(set(slugs)))
print("ext counts:", collections.Counter(os.path.splitext(s)[1] for s in slugs))
print("first 15:", slugs[:15])
print("last 10:", slugs[-10:])
# local root html set
local = set(f for f in os.listdir(base) if f.endswith(".html"))
print("local html:", len(local))
missing_local = [s for s in slugs if s not in local and s.replace(".html", "") + ".html" not in local]
print("search slugs not local:", len(missing_local), missing_local[:10])
extra_local = sorted(local - set(slugs) - {"about.html","glossary.html","home.html","index.html","search.html","live_home.html","probe_live.html","site-deployment.html"})
print("local html not in search index:", len(extra_local), extra_local[:20])
# pageNNN numbering
nums = []
for s in slugs:
    m = re.match(r"page(\d+)", s)
    if m: nums.append(int(m.group(1)))
print("max page num:", max(nums) if nums else None, "count page*:", len(nums))
