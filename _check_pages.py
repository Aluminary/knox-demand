import os, json, re, sys

base = "/c/Users/Nathans first comput/knox"
content = os.path.join(base, "content")
html = []
for root, dirs, files in os.walk(content):
    for f in files:
        if f.endswith(".html"):
            p = os.path.join(root, f)
            rel = os.path.relpath(p, content)
            html.append(rel)
html.sort()
print("content html files:", len(html))
print("first:", html[:5])
print("last:", html[-5:])

si_path = os.path.join(content, "search-index.json")
d = json.load(open(si_path, encoding="utf-8"))
pages = d.get("pages", [])
print("search-index pages:", len(pages))
slugs = [p.get("slug") for p in pages if p.get("slug")]
print("unique slugs:", len(set(slugs)))
print("index.html in si:", "index.html" in slugs)
print("sample slugs:", slugs[:5], slugs[-5:])

si_set = set(slugs)
html_set = set(html)
missing = sorted(html_set - si_set)
extra = sorted(si_set - html_set)
print("html not in si:", len(missing), missing[:20])
print("si not in html:", len(extra), extra[:20])