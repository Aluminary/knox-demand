import os, json

root = r"C:\Users\Nathans first comput\knox"
idx = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))["pages"]
slugs = {p["slug"] for p in idx}
local = {f for f in os.listdir(root) if f.endswith(".html")}
content_local = {f for f in local if f == "index.html" or f == "about.html" or f == "search.html" or (f.startswith("page") and "_" not in f[:6])}
print("index entries:", len(slugs))
print("local content-ish pages:", len(content_local))
print("local not in index:", len(content_local - slugs))
for s in sorted(content_local - slugs)[:20]:
    print("  ", s)
print("index not local:", len(slugs - local))
for s in sorted(slugs - local)[:20]:
    print("  ", s)
print("search.html indexed?", "search.html" in slugs)
print("about.html indexed?", "about.html" in slugs)
