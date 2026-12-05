import json, requests, os
os.chdir(r"C:\Users\Nathans first comput\knox")
local = json.load(open("search-index.json", encoding="utf-8"))["pages"]
live = json.loads(requests.get("https://5cd66aa1.knox-demand.pages.dev/search-index.json", timeout=30).text)["pages"]
ls = {p["slug"] for p in local}
vs = {p["slug"] for p in live}
print("local", len(ls), "live", len(vs))
print("local not live:", sorted(ls - vs)[:20])
print("live not local:", sorted(vs - ls)[:20])
print("same count:", len(ls) == len(vs))
