import json, re, os, urllib.request

os.chdir(r"C:\Users\Nathans first comput\knox")
BASE = "https://5cd66aa1.knox-demand.pages.dev"

# sitemap slugs
sitemap = open("content/sitemap.xml", encoding="utf-8", errors="replace").read()
locs = re.findall(r"<loc>(.*?)</loc>", sitemap)
sms = [u.split("/")[-1] for u in locs]
print("sitemap urls:", len(locs), "unique:", len(set(sms)))

# live SI
req = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=30) as r:
    si = json.load(r)
si_slugs = [p["slug"] for p in si["pages"]]
print("live SI pages:", len(si_slugs))

print("\nin sitemap not SI:")
for s in sorted(set(sms) - set(si_slugs)):
    print("  ", s)
print("\nin SI not sitemap:")
for s in sorted(set(si_slugs) - set(sms)):
    print("  ", s)

# analyze audit JSON
r = json.load(open("_audit_2026-12-04.json", encoding="utf-8"))
print("\naudit rows:", len(r))
types = {}
bad_urls = []
for x in r:
    for t in x.get("ld_types", []):
        types[t] = types.get(t, 0) + 1
    blob = json.dumps(x, ensure_ascii=False)
    if "https://https://" in blob or "3cae537a" in blob or "49ac77ed" in blob:
        bad_urls.append(x["slug"])
print("ld type counts:", sorted(types.items(), key=lambda kv: -kv[1])[:15])
print("pages with doubled/stale deploy URL in JSON-LD:", len(bad_urls))
print(bad_urls[:30])

no_meta = [x["slug"] for x in r if not (x.get("meta_desc") or "").strip()]
print("\nno meta (%d):" % len(no_meta))
print(no_meta)

# length stats for pages with meta
lens = sorted(len(x["meta_desc"]) for x in r if x.get("meta_desc"))
print("\nmeta len: min %d max %d median %d" % (lens[0], lens[-1], lens[len(lens)//2]))
print("meta <100 chars:", sum(1 for n in lens if n < 100))
print("meta >160 chars:", sum(1 for n in lens if n > 160))

titles = [x["title"] for x in r]
print("\nduplicate titles:", len(titles) - len(set(titles)))
print("title <30 chars:", sum(1 for t in titles if len(t) < 30))
print("title >60 chars:", sum(1 for t in titles if len(t) > 60))

# per-type pages with issues
for x in r:
    if x.get("ld_blocks") != 1:
        print("ld_blocks !=1:", x["slug"], x["ld_blocks"], x["ld_valid"])