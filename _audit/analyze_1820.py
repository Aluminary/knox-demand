import json, os, re, hashlib, urllib.request, urllib.error
from collections import Counter, defaultdict

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = json.load(open("_audit_5cd66aa1_20261206_1820.json", encoding="utf-8"))
print("rows:", len(rows))
print("http:", Counter(r["http"] for r in rows))
print("noindex:", sum(1 for r in rows if "noindex" in (r.get("x_robots") or "").lower()))
print("no canonical:", sum(1 for r in rows if not r.get("canonical")))
print("soft404:", sum(1 for r in rows if r.get("soft_404")))
print("missing meta:", sum(1 for r in rows if not r.get("meta")))
print("meta <150:", sum(1 for r in rows if r.get("meta") and len(r["meta"]) < 150))
print("title <50:", sum(1 for r in rows if r.get("title_len", 0) < 50))
print("no h1:", sum(1 for r in rows if r.get("h1_count", 0) == 0))
print("multi h1:", sum(1 for r in rows if r.get("h1_count", 0) > 1))
print("ld 0:", sum(1 for r in rows if r.get("ld_count", 0) == 0))
print("ld invalid:", sum(1 for r in rows if r.get("ld_count", 0) > 0 and not r.get("ld_valid")))
print("malformed host:", sum(1 for r in rows if r.get("malformed_host")))
print("not in si:", sum(1 for r in rows if r.get("not_in_si")))
print("title differs:", sum(1 for r in rows if r.get("title_differs")))
print("issue rows:", sum(1 for r in rows if r.get("issues")))

print("\n-- soft 404 --")
for r in rows:
    if r.get("soft_404"):
        print(r["path"], r["http"], r.get("size"), r.get("title", "")[:60])

print("\n-- no index --")
for r in rows:
    if r.get("not_in_si"):
        print(r["path"], r["http"], r.get("issues"))

print("\n-- malformed host --")
for r in rows:
    if r.get("malformed_host"):
        print(r["path"], r.get("issues"))

print("\n-- title differs --")
for r in rows:
    if r.get("title_differs"):
        print(r["path"], repr(r.get("title")), r.get("issues"))

print("\n-- all issue rows --")
for r in rows:
    if r.get("issues"):
        print(f"{r['path']:42} {r['http']} meta={bool(r.get('meta'))} h1={r.get('h1_count')} ld={r.get('ld_count')}/{r.get('ld_valid')} badhost={bool(r.get('malformed_host'))} soft={bool(r.get('soft_404'))} notsi={bool(r.get('not_in_si'))} diff={bool(r.get('title_differs'))} | {r.get('issues')}")

# duplicate titles
groups = defaultdict(list)
for r in rows:
    if r.get("title"):
        groups[r["title"]].append(r["path"])
dups = {k: v for k, v in groups.items() if len(v) > 1}
print("\ndup title groups:", len(dups), "pages:", sum(len(v) for v in dups.values()))
for k, v in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:10]:
    print(len(v), repr(k[:90]), v[:4])

# search index
local = json.load(open("search-index.json", encoding="utf-8"))["pages"]
print("\nlocal si entries:", len(local), "unique:", len({p["slug"] for p in local}))
print("si empty desc:", sum(1 for p in local if not p.get("description")))
print("si no id:", sum(1 for p in local if not p.get("id")))
ids = [p.get("id") for p in local if p.get("id") is not None]
print("si ids:", sorted(ids)[:30])
print("si id gaps:", sorted(set(range(0, max(ids) + 1)) - set(ids)) if ids else None)
slugset = {p["slug"] for p in local}
rowslugs = {r["path"].replace(".html", "") if not r["path"].endswith("index") else "index" for r in rows}
print("row paths:", len(rowslugs))
print("si not audited:", sorted(slugset - rowslugs)[:20], len(slugset - rowslugs))
print("audited not in si:", sorted(rowslugs - slugset)[:20], len(rowslugs - slugset))

# deployed index
req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    dep = r.read()
print("\ndeployed si bytes:", len(dep), "md5:", hashlib.md5(dep).hexdigest())
print("local si md5:", hashlib.md5(open("search-index.json", "rb").read()).hexdigest())
print("identical:", dep == open("search-index.json", "rb").read())
try:
    dj = json.loads(dep)
    print("deployed pages:", len(dj.get("pages", [])), "unique:", len({p.get("slug") for p in dj.get("pages", [])}))
except Exception as e:
    print("deployed si parse err", e)
