import json, urllib.request

url = "https://5cd66aa1.knox-demand.pages.dev/search-index.json"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    d = json.load(r)
pages = d.get("pages", d) if isinstance(d, dict) else d
print("top keys:", list(d.keys()) if isinstance(d, dict) else "list")
print("count:", len(pages))
ids = [p.get("id") for p in pages]
slugs = [p.get("slug") for p in pages]
print("ids sequential:", ids == list(range(len(pages))))
print("ids unique:", len(set(ids)) == len(ids))
print("slugs unique:", len(set(slugs)) == len(slugs))
required = ["id", "slug", "title", "description", "keywords", "body_keywords"]
missing = [(i, [k for k in required if k not in p]) for i, p in enumerate(pages) if any(k not in p for k in required)]
print("entries missing required fields:", len(missing), missing[:5])
print("empty titles:", sum(1 for p in pages if not p.get("title")))
print("empty descriptions:", sum(1 for p in pages if not p.get("description")))
print("sample:", json.dumps(pages[0], ensure_ascii=False)[:300])
