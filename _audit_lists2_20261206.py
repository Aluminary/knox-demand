import json, urllib.request, re, os, collections

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except Exception as e:
        return 0, str(e).encode()

# bogus paths
for p in ["/nope-xyz-20261206.html", "/page999.html", "/does-not-exist"]:
    st, data = get(p)
    head = data[:200].decode("utf-8", "replace").replace("\n", " ")
    print("BOGUS", p, st, "bytes", len(data), "html:", b"<html" in data[:2000].lower(), head[:120])

# local html files
root = r"C:\Users\Nathans first comput\knox"
files = [f for f in os.listdir(root) if f.lower().endswith(".html")]
print("\nLOCAL html count:", len(files))
names = sorted(files)
print("sample:", names[:5], "...", names[-5:])
print("index-ish:", [f for f in names if "index" in f.lower()][:20])

# search index slugs
st, data = get("/search-index.json")
idx = json.loads(data)
pages = idx.get("pages", idx)
slugs = [p.get("slug") for p in pages]
print("\nSI count:", len(slugs), "unique:", len(set(slugs)))
# normalize local .html slugs
local_slugs = set(files)
si_slugs = set(slugs)
print("SI not local:", len(si_slugs - local_slugs), sorted(list(si_slugs - local_slugs))[:10])
print("local not SI:", len(local_slugs - si_slugs), sorted(list(local_slugs - si_slugs))[:30])
print("SI sample mid:", sorted(si_slugs)[300:305])