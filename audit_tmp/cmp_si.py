import json, re, xml.etree.ElementTree as ET

s = open("audit_tmp/prod_sitemap.xml", encoding="utf-8", errors="replace").read()
locs = re.findall(r"<loc>(.*?)</loc>", s, re.S)
print("sitemap <loc> count:", len(locs))
print("first:", locs[:3])
print("last:", locs[-3:])
print("unique:", len(set(locs)))
print("host:", set(u.split("/")[2] for u in locs))

si = json.load(open("/tmp/si_live.json", encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}
print("\nsearch index entries:", len(si_slugs))

def norm(u):
    u = u.strip()
    if u.endswith(".html"):
        u = u[:-5]
    if not u.endswith("/"):
        u += "/"
    return u

sm = {norm(u) for u in locs}
si_norm = {norm("https://knox-demand.pages.dev/" + x) for x in si_slugs}
print("\nin sitemap not in index:", len(sm - si_norm))
for u in sorted(sm - si_norm)[:20]:
    print("  ", u)
print("in index not in sitemap:", len(si_norm - sm))
for u in sorted(si_norm - sm)[:20]:
    print("  ", u)