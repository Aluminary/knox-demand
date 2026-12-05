import json, os, re, glob, collections

res = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
print("results:", len(res))

repo_pages = set()
for f in glob.glob("page*.html"):
    repo_pages.add(f[:-5])
repo_pages |= {"about", "glossary"}
repo_pages = {p for p in repo_pages if not p.startswith(("_", "live_", "home"))}

si_slugs = set(r["slug"] for r in res)
print("repo page files:", len(repo_pages))
print("repo not in search-index:", sorted(repo_pages - si_slugs)[:40], "count", len(repo_pages - si_slugs))
print("search-index not in repo:", sorted(si_slugs - repo_pages)[:40], "count", len(si_slugs - repo_pages))

print("\n--- ld type distribution ---")
types = collections.Counter()
for r in res:
    for t in r.get("ld_types", []):
        types[t] += 1
print(types.most_common(20))

req = {"BreadcrumbList", "Organization"}
missing = collections.defaultdict(list)
for r in res:
    ts = set(r.get("ld_types", []))
    for need in req:
        if need not in ts:
            missing[need].append(r["slug"])
    if not (ts & {"Article", "HowTo", "FAQPage", "WebPage", "Service"}):
        missing["no-content-type"].append(r["slug"])
print("\nmissing BreadcrumbList:", len(missing.get("BreadcrumbList", [])), missing.get("BreadcrumbList", [])[:10])
print("missing Organization:", len(missing.get("Organization", [])), missing.get("Organization", [])[:10])
print("no content type:", len(missing.get("no-content-type", [])), missing.get("no-content-type", [])[:10])

tl = [(len(r.get("title") or ""), r["slug"]) for r in res]
ml = [(len(r.get("meta_desc") or ""), r["slug"]) for r in res]
print("\ntitle len: min", min(tl)[0], "max", max(tl)[0])
print("meta len: min", min(ml)[0], "max", max(ml)[0])
print("title <30:", sum(1 for x in tl if x[0] < 30), "title >60:", sum(1 for x in tl if x[0] > 60))
print("meta <100:", sum(1 for x in ml if 0 < x[0] < 100), "meta >180:", sum(1 for x in ml if x[0] > 180))

print("\n--- pages with no meta ---")
for r in res:
    if not (r.get("meta_desc") or "").strip():
        print(r["slug"], "|", r.get("title")[:60], "| ld:", r.get("ld_types"), "| bytes:", r.get("bytes"))

print("\n--- h1 count !=1 ---")
print([(r["slug"], r["h1_count"]) for r in res if r.get("h1_count", 1) != 1][:20])

print("\n--- first 20 / last 10 slugs ---")
print([r["slug"] for r in res[:20]])
print([r["slug"] for r in res[-10:]])