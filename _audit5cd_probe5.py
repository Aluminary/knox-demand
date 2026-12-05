import json, os
os.chdir(r"C:/Users/Nathans first comput/knox")
d = json.load(open("search-index.json", encoding="utf-8-sig"))
print("type", type(d).__name__, "len", len(d))
if isinstance(d, dict):
    print("keys", list(d)[:10])
    print("type pages", type(d.get("pages")).__name__)
else:
    print("first 3", d[:3])
