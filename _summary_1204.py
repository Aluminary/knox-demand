import json, os, collections, re

os.chdir(r"C:\Users\Nathans first comput\knox")
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
print("total:", len(r))
print("statuses:", collections.Counter(x.get("status") for x in r))
print("fallbacks:", sum(1 for x in r if x.get("is_fallback")))

titles = collections.Counter(x["title"] for x in r)
nonunique = {t: n for t, n in titles.items() if n > 1}
dup_pages = sum(n for n in nonunique.values())
print("\nunique titles:", len(titles))
print("titles shared by >1 page:", len(nonunique), "pages in those groups:", dup_pages)
print("\ntop duplicate groups:")
for t, n in sorted(nonunique.items(), key=lambda kv: -kv[1])[:15]:
    ex = [x["slug"] for x in r if x["title"] == t][:3]
    print(f"  {n:3d}  {t[:95]}  e.g. {ex}")

# duplicates by prefix
def pref(s):
    m = re.match(r"(page\d+)", s)
    return m.group(1) if m else s
dup_pref = collections.Counter()
for x in r:
    if titles[x["title"]] > 1:
        dup_pref[pref(x["slug"])] += 1
print("\npages with duplicate titles by page group (top):")
for k, v in dup_pref.most_common(10):
    print(" ", k, v)

print("\nmissing meta:", [x["slug"] for x in r if not (x.get("meta_desc") or "").strip()])
print("count missing meta:", sum(1 for x in r if not (x.get("meta_desc") or "").strip()))

print("\nno h1:", [x["slug"] for x in r if not (x.get("h1") or "").strip()])
print("h1 == title count:", sum(1 for x in r if (x.get("h1") or "").strip() == (x.get("title") or "").strip()))

# redirects
redir = [x for x in r if x.get("final_url") and x["final_url"].rstrip("/") != (x["url"].rstrip("/"))]
print("\nredirected pages:", len(redir))
for x in redir[:5]:
    print(" ", x["slug"], "->", x["final_url"])

# meta length for those with meta
lens = [len(x["meta_desc"]) for x in r if x.get("meta_desc")]
print("\nmeta present:", len(lens), "min", min(lens), "max", max(lens), "median", sorted(lens)[len(lens)//2])
print("meta 50-160:", sum(1 for n in lens if 50 <= n <= 160))

# ld types
types = collections.Counter()
for x in r:
    for t in x["ld_types"]:
        types[t] += 1
print("\nld type blocks:", types)
print("pages with >1 type:", [(x["slug"], x["ld_types"]) for x in r if len(x["ld_types"]) > 1][:10])