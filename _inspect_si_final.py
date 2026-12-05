import json, os
p = r"C:\Users\Nathans first comput\knox\search-index.json"
d = json.load(open(p, encoding="utf-8"))
print("type:", type(d).__name__)
if isinstance(d, dict):
    print("top keys:", list(d.keys()))
    pages = d.get("pages", [])
    print("pages:", len(pages))
    if pages:
        print("first:", json.dumps(pages[0], indent=1)[:800])
        print("keys:", list(pages[0].keys()))
        slugs = [x.get("slug") for x in pages]
        print("blank slugs:", sum(1 for s in slugs if not s))
        print("unique slugs:", len(set(slugs)))
