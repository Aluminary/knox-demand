import json, os, urllib.request

os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"

req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    live = json.load(r)
live_slugs = [p["slug"] for p in live["pages"]]
print("live SI pages:", len(live_slugs), "unique:", len(set(live_slugs)))

local = {f for f in os.listdir("content") if f.endswith(".html")}
print("content html:", len(local))

live_set = set(live_slugs)
print("\nin content but NOT in live SI (%d):" % len(local - live_set))
for f in sorted(local - live_set)[:50]:
    print("  ", f)
print("\nin live SI but NOT on local disk (%d):" % len(live_set - local))
for f in sorted(live_set - local)[:50]:
    print("  ", f)

print("\nfirst 10 live:", live_slugs[:10])
print("last 5 live:", live_slugs[-5:])