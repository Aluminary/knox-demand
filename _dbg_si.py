import json, urllib.request, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": UA})
with urllib.request.urlopen(req, timeout=30) as r:
    si = json.loads(r.read().decode("utf-8", "replace"))

print("top type:", type(si).__name__, "keys:", list(si.keys())[:10] if isinstance(si, dict) else len(si))
pages = si.get("pages") if isinstance(si, dict) else si
print("pages:", len(pages))
print("sample:", json.dumps(pages[0], indent=1)[:800])
print("last:", json.dumps(pages[-1], indent=1)[:400])

# check keys
if isinstance(pages[0], dict):
    print("fields:", sorted(pages[0].keys()))
