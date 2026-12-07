import json, urllib.request, os, re, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except Exception as e:
        return 0, str(e).encode()

st, data = get("/search-index.json")
pages = json.loads(data).get("pages", json.loads(data))
slugs = [p.get("slug") for p in pages]
root = r"C:\Users\Nathans first comput\knox"
files = [f for f in os.listdir(root) if f.lower().endswith(".html")]
real = [f for f in files if not f.startswith("_") and f not in ("probe_live.html", "site-deployment.html")]
print("non-temp html:", len(real))
print("in SI:", sum(1 for f in real if f in set(slugs)))
print("real not SI:", sorted(set(real) - set(slugs)))
print("SI not real:", sorted(set(slugs) - set(real))[:20])

for s in ["index.html", "about.html", "glossary.html", "search.html", "browse.html", "site-deployment.html", "page01-afford.html", "page99_repair-service-repair-services.html"]:
    print(s, "->", "IN SI" if s in set(slugs) else "not in SI", "exists local:", os.path.exists(os.path.join(root, s)))

# SI id range / duplicates
ids = [p.get("id") for p in pages]
print("id min/max:", min(ids), max(ids), "unique ids:", len(set(ids)))
# slug pattern counts
pref = collections.Counter(re.sub(r"^page(\d+)_.*", r"page\1", s) if s.startswith("page") else s for s in slugs)
print("distinct page prefixes:", len(pref))
print("max page num:", max(int(k[4:]) for k in pref if k.startswith("page")))