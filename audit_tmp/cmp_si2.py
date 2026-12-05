import json, re

s = open("audit_tmp/prod_sitemap.xml", encoding="utf-8", errors="replace").read()
locs = re.findall(r"<loc>(.*?)</loc>", s, re.S)
print("sitemap locs:", len(locs), "unique:", len(set(locs)))

def path_of(u):
    u = u.strip()
    if "://" in u:
        u = u.split("://", 1)[1]
    u = u.split("/", 1)[1] if "/" in u else ""
    if u.endswith(".html"):
        u = u[:-5]
    return u

sm = {path_of(u) for u in locs}
si = json.load(open("/tmp/si_live.json", encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}
print("sitemap paths:", len(sm), "index slugs:", len(si_slugs))
print("\nin sitemap not index:", len(sm - si_slugs))
for x in sorted(sm - si_slugs):
    print("  ", x)
print("\nin index not sitemap:", len(si_slugs - sm))
for x in sorted(si_slugs - sm):
    print("  ", x)