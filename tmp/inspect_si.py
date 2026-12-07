import json, os, sys

paths = [
    "content/search-index.json",
    "site_si.json",
    "tmp/live_si.json",
    "tmp/apex_si.json",
]

for p in paths:
    print("=" * 60)
    print(p, os.path.getsize(p) if os.path.exists(p) else "MISSING")
    if not os.path.exists(p):
        continue
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        print("ERR", e)
        continue
    if isinstance(d, dict):
        print("keys:", list(d.keys()))
        pages = d.get("pages", [])
    elif isinstance(d, list):
        pages = d
    else:
        print("unknown type", type(d))
        continue
    print("entries:", len(pages))
    if pages:
        print("first keys:", list(pages[0].keys()))
        print("first:", {k: pages[0][k] for k in list(pages[0])[:4] if k in pages[0]})
        slugs = [x.get("slug") for x in pages if isinstance(x, dict)]
        print("unique slugs:", len(set(slugs)), "empty:", sum(1 for s in slugs if not s))
        print("sample slugs:", slugs[:5])