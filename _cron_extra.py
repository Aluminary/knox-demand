import os, urllib.request, concurrent.futures
BASE = "https://5cd66aa1.knox-demand.pages.dev"
local_pages = sorted(f for f in os.listdir(".") if f.endswith(".html"))
req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
import json
slugs = set(p.get("slug") for p in json.load(urllib.request.urlopen(req, timeout=60)).get("pages", []))
extra = [s for s in local_pages if s not in slugs]
print("extra count:", len(extra))

def check(s):
    try:
        r = urllib.request.urlopen(BASE + "/" + s, timeout=20)
        return s, r.status, len(r.read())
    except Exception as e:
        return s, getattr(e, "code", str(e)), 0

with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    res = list(ex.map(check, extra[:120]))
ok = [r for r in res if r[1] == 200]
print("sample extras 200:", len(ok), "of", len(res))
print(ok[:20])
print("non-200 sample:", [r for r in res if r[1] != 200][:10])