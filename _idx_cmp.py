import json, hashlib

a = json.load(open("search-index.json", encoding="utf-8"))
b = json.load(open("_live_si.json", encoding="utf-8"))
sa = {p["slug"] for p in a["pages"]}
sb = {p["slug"] for p in b["pages"]}
print("local index:", len(sa), "live index:", len(sb))
print("identical slugs:", sa == sb)
print("only local:", len(sa - sb), sorted(sa - sb)[:10])
print("only live:", len(sb - sa), sorted(sb - sa)[:10])
print("local sha:", hashlib.sha256(open("search-index.json", "rb").read()).hexdigest()[:16])
print("live sha:  ", hashlib.sha256(open("_live_si.json", "rb").read()).hexdigest()[:16])
