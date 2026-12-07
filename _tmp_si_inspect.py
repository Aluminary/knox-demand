import json, sys
p = "search-index.json"
d = json.load(open(p))
if isinstance(d, dict):
    print("keys:", list(d.keys()))
    for k, v in d.items():
        print(" ", k, type(v).__name__, len(v) if isinstance(v, (list, dict)) else v)
else:
    print("list len:", len(d))
    print(json.dumps(d[:2], indent=1)[:1200])