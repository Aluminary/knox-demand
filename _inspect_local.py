import json, os, sys

base = "/c/Users/Nathans first comput/knox"
for p in ["content/search-index.json", "search-index.json", "knoxdemand/search-index.json"]:
    fp = os.path.join(base, p)
    if not os.path.exists(fp):
        print("MISSING", p); continue
    d = json.load(open(fp, encoding="utf-8"))
    print("==", p, type(d).__name__, len(d))
    if isinstance(d, dict):
        print("keys:", list(d.keys())[:10])
        for k in list(d.keys())[:1]:
            v = d[k]
            print(k, type(v).__name__, (len(v) if hasattr(v, "__len__") else ""))
            print(repr(v)[:600])
    else:
        print("first:", json.dumps(d[0], ensure_ascii=False)[:600])
        print("last:", json.dumps(d[-1], ensure_ascii=False)[:300])
    slugs = []
    if isinstance(d, list):
        for x in d:
            if isinstance(x, dict):
                slugs.append(x.get("slug"))
    elif isinstance(d, dict):
        for k, v in d.items():
            if isinstance(v, dict) and "slug" in v: slugs.append(v["slug"])
            elif isinstance(v, str): slugs.append(v)
    print("slugs count:", len(slugs), "unique:", len(set(slugs)))
    print("first slugs:", slugs[:5])
    print("last slugs:", slugs[-5:])
    print()