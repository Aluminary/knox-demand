import urllib.request, json, os

BASE = "https://5cd66aa1.knox-demand.pages.dev"
ROOT = r"C:\Users\Nathans first comput\knox"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.getcode(), r.read()

code, body = get(BASE + "/search-index.json")
print("live search-index:", code, len(body), body[:80])
live = json.loads(body)
print("live type:", type(live).__name__, "keys:", list(live)[:5] if isinstance(live, dict) else len(live))
pages = live.get("pages", live) if isinstance(live, dict) else live
print("live pages:", len(pages))
live_slugs = set(p.get("slug") for p in pages)
local = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))["pages"]
local_slugs = set(p["slug"] for p in local)
print("local pages:", len(local_slugs))
print("live not local:", len(live_slugs - local_slugs), list(live_slugs - local_slugs)[:10])
print("local not live:", len(local_slugs - live_slugs), list(local_slugs - live_slugs)[:10])
print("search.html in live index:", "search.html" in live_slugs)
print("index.html in live index:", "index.html" in live_slugs)
print("sample live slugs:", list(live_slugs)[:5])
