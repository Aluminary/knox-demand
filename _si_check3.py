import json, os, re
base = r"C:\Users\Nathans first comput\knox"
d = json.load(open(os.path.join(base, "search-index.json")))
pages = d["pages"]
print("entries:", len(pages))
from collections import Counter
print("first:", pages[0])
print("last:", pages[-1])
slugs = [p.get("slug") for p in pages]
print("unique slugs:", len(set(slugs)))
print("extensions:", Counter(os.path.splitext(s)[1] for s in slugs))
print("non-page:", [s for s in slugs if not re.match(r'^page\d+|^(index|about|home|glossary)\.html$', s)][:20])