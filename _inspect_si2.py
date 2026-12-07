import json, os

root = r"C:/Users/Nathans first comput/knox"
si = json.load(open(os.path.join(root, "content/search-index.json"), encoding="utf-8"))
pages = si.get("pages", si) if isinstance(si, dict) else si
print("index count:", len(pages))
slugs = [p.get("slug") for p in pages]
print("sample:", slugs[:5], "...", slugs[-5:])
print("with .html:", sum(1 for s in slugs if s and s.endswith(".html")))

files = [f[:-5] for f in os.listdir(os.path.join(root, "content")) if f.endswith(".html")]
print("content html:", len(files))
missing = [f for f in files if f not in slugs and f + ".html" not in slugs]
extra = [s for s in slugs if s not in files and s[:-5] not in files]
print("files not in index:", len(missing), missing[:20])
print("index not in files:", len(extra), extra[:20])
print("index root pages:", [s for s in slugs if s in ("index.html", "", "home", "index")])
