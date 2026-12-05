import json, os, re, glob

ROOT = r"C:/Users/Nathans first comput/knox"
os.chdir(ROOT)

print("=== content html count ===")
content_html = sorted(glob.glob("content/*.html"))
print(len(content_html))
print([os.path.basename(p) for p in content_html[:10]])

print("\n=== content index/search ===")
for n in ("content/index.html", "content/search.html"):
    print(n, os.path.exists(n))

print("\n=== local search-index ===")
p = "search-index.json"
print("exists", os.path.exists(p), "size", os.path.getsize(p) if os.path.exists(p) else 0)
if os.path.exists(p):
    d = json.load(open(p, encoding="utf-8-sig"))
    pages = d.get("pages") if isinstance(d, dict) else d
    print("type", type(pages).__name__, "count", len(pages))
    if isinstance(pages, list) and pages:
        print("first keys", sorted(pages[0].keys()))
        print("first slug", pages[0].get("slug"))

print("\n=== live search-index ===")
import urllib.request
req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/search-index.json",
                             headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read().decode("utf-8-sig", "replace")
        print("http", r.status, "bytes", len(raw))
    d = json.loads(raw)
    pages = d.get("pages") if isinstance(d, dict) else d
    print("pages", len(pages))
    if isinstance(pages, list) and pages:
        print("first", json.dumps(pages[0], indent=1)[:900])
    slugs = [x.get("slug") for x in pages] if isinstance(pages, list) else []
    print("slug0..3", slugs[:4])
    print("unique slugs", len(set(slugs)))
except Exception as e:
    print("ERR", type(e).__name__, e)
