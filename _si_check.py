import json, os
base = r"C:\Users\Nathans first comput\knox"
d = json.load(open(os.path.join(base, "search-index.json")))
print("type:", type(d))
if isinstance(d, dict):
    print("keys:", list(d.keys())[:20])
    print("len:", len(d))
    for k in list(d.keys())[:3]:
        print("---", k, "=>", str(d[k])[:500])
else:
    print("len:", len(d))
    print(json.dumps(d[:3], indent=1)[:2000])