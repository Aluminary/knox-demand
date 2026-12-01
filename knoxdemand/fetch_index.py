import json, urllib.request, sys

BASE = "https://5cd66aa1.knox-demand.pages.dev"
out = sys.argv[1] if len(sys.argv) > 1 else "knoxdemand/search-index.json"

req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=60) as r:
    raw = r.read().decode("utf-8", "ignore")
    status = r.status

with open(out, "w") as f:
    f.write(raw)

data = json.loads(raw)
pages = data["pages"]
print("status:", status)
print("num pages:", len(pages))
print("sample:", json.dumps(pages[0], indent=2)[:300])
