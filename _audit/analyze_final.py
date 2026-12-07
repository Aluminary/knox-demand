import json, os, re, hashlib, urllib.request
from collections import Counter, defaultdict

BASE = "https://5cd66aa1.knox-demand.pages.dev"
rows = json.load(open("_audit/final_20261206_1945.json", encoding="utf-8"))
index = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si = {p["slug"]: p for p in index}
print("rows:", len(rows), "index entries:", len(index), "unique index slugs:", len(si))

print("\nHTTP:", Counter(r["http"] for r in rows))
print("soft 404:", [r["path"] for r in rows if r.get("soft_404")])
print("noindex header:", sum(1 for r in rows if "noindex" in (r.get("x_robots") or "").lower()))
print("canonical present:", sum(1 for r in rows if r.get("canonical")))
print("missing meta:", sum(1 for r in rows if not r.get("meta")))
print("meta <150:", sum(1 for r in rows if r.get("meta") and len(r["meta"]) < 150))
print("meta 150-160:", sum(1 for r in rows if r.get("meta") and 150 <= len(r["meta"]) <= 160))
print("meta >160:", sum(1 for r in rows if r.get("meta") and len(r["meta"]) > 160))
print("title <50:", sum(1 for r in rows if r.get("title_len", 0) < 50))
print("title 50-60:", sum(1 for r in rows if 50 <= r.get("title_len", 0) <= 60))
print("title >60:", sum(1 for r in rows if r.get("title_len", 0) > 60))
print("no H1:", sum(1 for r in rows if r.get("h1_count", 0) == 0))
print("multi H1:", sum(1 for r in rows if r.get("h1_count", 0) > 1))
print("0 JSON-LD blocks:", sum(1 for r in rows if r.get("ld_blocks", 0) == 0))
print("invalid JSON-LD:", sum(1 for r in rows if r.get("ld_invalid", 0) > 0))
print("malformed host:", sum(1 for r in rows if r.get("malformed_host")))
print("FAQPage pages:", sum(1 for r in rows if "FAQPage" in (r.get("ld_types") or [])))
print("FAQPage with 0 questions:", sum(1 for r in rows if "FAQPage" in (r.get("ld_types") or []) and r.get("faq_questions", 0) == 0))
print("Article pages:", sum(1 for r in rows if "Article" in (r.get("ld_types") or [])))
print("BreadcrumbList pages:", sum(1 for r in rows if "BreadcrumbList" in (r.get("ld_types") or [])))

print("\n-- soft 404s --")
for r in rows:
    if r.get("soft_404"):
        print(r["path"], r["http"], r["bytes"], repr(r["title"][:70]))

print("\n-- in index / not --")
print("in index:", sum(1 for r in rows if r["path"] in si))
print("not in index:", [r["path"] for r in rows if r["path"] not in si])
print("index slugs missing from crawl:", sorted(set(si) - {r["path"] for r in rows}))

print("\n-- pages with title mismatch vs index --")
for r in rows:
    if r["path"] in si and r.get("title_differs"):
        print(r["path"], "| page:", repr(r.get("title")), "| si:", repr(r.get("si_title")))

print("\n-- pages with meta empty in index but present on page --")
print("si empty desc:", sum(1 for p in index if not p.get("description")))
print("si no id:", sum(1 for p in index if not p.get("id")))
ids = sorted(p["id"] for p in index if p.get("id") is not None)
print("ids:", ids[:30], "..." if len(ids) > 30 else "")
print("id gaps:", sorted(set(range(0, max(ids) + 1)) - set(ids)) if ids else None)

print("\n-- duplicate titles --")
groups = defaultdict(list)
for r in rows:
    if r.get("title"):
        groups[r["title"]].append(r["path"])
dups = {k: v for k, v in groups.items() if len(v) > 1}
print("dup groups:", len(dups), "pages:", sum(len(v) for v in dups.values()))
for k, v in sorted(dups.items(), key=lambda kv: -len(kv[1]))[:10]:
    print(len(v), repr(k[:90]), v[:5])

print("\n-- issue detail: pages with any real page-level issue --")
def issues(r):
    out = []
    if r.get("soft_404"):
        out.append("SOFT404")
    if not r.get("meta"):
        out.append("NO_META")
    elif len(r["meta"]) < 150:
        out.append(f"META_{len(r['meta'])}")
    if r.get("h1_count", 0) == 0:
        out.append("NO_H1")
    if r.get("h1_count", 0) > 1:
        out.append("MULTI_H1")
    if r.get("ld_blocks", 0) == 0:
        out.append("NO_LD")
    if r.get("ld_invalid", 0) > 0:
        out.append("BAD_LD_JSON")
    if r.get("malformed_host"):
        out.append("BAD_LD_HOST")
    if "FAQPage" in (r.get("ld_types") or []) and r.get("faq_questions", 0) == 0:
        out.append("EMPTY_FAQ")
    if not r.get("canonical"):
        out.append("NO_CANON")
    if "noindex" in (r.get("x_robots") or "").lower():
        out.append("NOINDEX")
    if r["path"] not in si:
        out.append("NOT_IN_SI")
    if r["path"] in si and r.get("title_differs"):
        out.append("TITLE_DIFFERS")
    return out

flagged = [r for r in rows if issues(r) and not (len(issues(r)) == 1 and issues(r)[0] == "NOINDEX" and r["path"] not in si)]
print("flagged pages (excluding global noindex-only):", len(flagged))
for r in flagged:
    print(f"{r['path']:50} {r['http']} {issues(r)}")

print("\n-- schema type combos --")
print(Counter(tuple(sorted(r.get("ld_types") or [])) for r in rows).most_common(12))

print("\n-- size distribution --")
sizes = [r["bytes"] for r in rows]
print("min", min(sizes), "max", max(sizes), "median", sorted(sizes)[len(sizes)//2])
print("under 4000:", sum(1 for s in sizes if s < 4000))

# deployed search index
req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
dep = urllib.request.urlopen(req, timeout=30).read()
local = open("search-index.json", "rb").read()
print("\ndeployed si bytes:", len(dep), "md5:", hashlib.md5(dep).hexdigest())
print("local si bytes:", len(local), "md5:", hashlib.md5(local).hexdigest())
print("identical:", dep == local)
try:
    dj = json.loads(dep)
    print("deployed pages:", len(dj.get("pages", [])), "unique:", len({p.get("slug") for p in dj.get("pages", [])}))
except Exception as e:
    print("deployed si parse err:", repr(e))
