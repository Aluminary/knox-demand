import json, os, re, sys, time
from collections import Counter

root = r"C:\Users\Nathans first comput\knox"
d = json.load(open(os.path.join(root, "search-index.json"), encoding="utf-8"))
pages = d.get("pages", d if isinstance(d, list) else [])
print("pages in index:", len(pages))
print("unique slugs:", len({p.get("slug") for p in pages}))
slugs = [p.get("slug") for p in pages]
print("first:", slugs[:3])
print("last:", slugs[-3:])
print("non-html:", sum(1 for s in slugs if not (s or "").endswith(".html")))
print("types:", Counter(type(p).__name__ for p in pages))
