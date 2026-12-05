import json
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
idx = json.load(open("_live_si.json", encoding="utf-8"))["pages"]
slugs = [p["slug"] for p in idx]

def check(s):
    try:
        r = requests.get(BASE + "/" + s, timeout=20, allow_redirects=False,
                         headers={"User-Agent": "Mozilla/5.0"})
        return r.status_code, r.headers.get("location", "")
    except Exception as e:
        return "ERR", str(e)[:60]

with ThreadPoolExecutor(max_workers=24) as ex:
    res = list(ex.map(check, slugs))

print(Counter(r[0] for r in res))
print("sample:")
for s, (c, loc) in list(zip(slugs, res))[:10]:
    print(f"  {s:55s} {c} -> {loc[:80]}")
