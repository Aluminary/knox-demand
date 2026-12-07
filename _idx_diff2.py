import json, os

root = r"C:\Users\Nathans first comput\knox"
idx = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))["pages"]
slugs = {p["slug"] for p in idx}
content = {f for f in os.listdir(os.path.join(root, "content")) if f.endswith(".html")}
print("index entries:", len(slugs), "unique:", len(slugs))
print("content html:", len(content))
missing = sorted(content - slugs)
print("content pages NOT in index:", len(missing))
for f in missing:
    print("   ", f)
print("index entries not in content:", len(slugs - content))
for f in sorted(slugs - content)[:10]:
    print("   ", f)
