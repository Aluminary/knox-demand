import json, os

si = {p["slug"][:-5] if p["slug"].endswith(".html") else p["slug"]
      for p in json.load(open("search-index.json", encoding="utf-8"))["pages"]}
root = {f[:-5] for f in os.listdir(".") if f.endswith(".html") and not f.startswith("_")}
content = {f[:-5] for f in os.listdir("content") if f.endswith(".html") and not f.startswith("_")}

print("root:", len(root), "content:", len(content), "SI:", len(si))
print("root not SI:", len(root - si))
print("content not SI:", len(content - si))
print("\ncontent not SI sample:", sorted(content - si)[:20])
print("\nroot not SI sample:", sorted(root - si)[:15])
print("\nSI not on disk (root/content):", len(si - root - content))
missing = sorted(si - root - content)
print(missing[:20])