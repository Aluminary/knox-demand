import csv, json, re
from collections import Counter

def norm_path(slug):
    s = slug.strip()
    if s.endswith(".html"):
        s = s[:-5]
    if s in ("", "index", "index.html"):
        return "index"
    return s

# sitemap vs search index (path-only, host ignored)
s = open("audit_tmp/prod_sitemap.xml", encoding="utf-8", errors="replace").read()
locs = re.findall(r"<loc>(.*?)</loc>", s, re.S)
sm = {norm_path(u.split("/", 3)[-1]) for u in locs}
si = json.load(open("/tmp/si_live.json", encoding="utf-8"))["pages"]
si_slugs = {norm_path(p["slug"]) for p in si}
print("sitemap urls:", len(locs), "unique paths:", len(sm), "index paths:", len(si_slugs))
print("sitemap-only:", sorted(sm - si_slugs)[:20], "count", len(sm - si_slugs))
print("index-only:", sorted(si_slugs - sm)[:20], "count", len(si_slugs - sm))

for label, path in [("5cd66aa1", "audit_tmp/audit_live.csv"), ("production", "audit_tmp/audit_prod.csv")]:
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    print("\n==", label)
    canon = Counter()
    for r in rows:
        c = r["canonical"]
        if not c:
            canon["none"] += 1
        elif "3cae537a" in c:
            canon["old 3cae537a"] += 1
        elif "knox-demand.pages.dev" in c:
            canon["production"] += 1
        else:
            canon["other"] += 1
    print("canonical:", canon)
    print("ld block counts:", Counter(r["ld_blocks"] for r in rows))
    print("pages with no ld:", [r["slug"] for r in rows if r["ld_blocks"] == "0"])
    print("pages with 2 ld:", [(r["slug"], r["ld_types"]) for r in rows if r["ld_blocks"] == "2"])
    # duplicate groups detail
    tc = Counter(r["title"] for r in rows if r["title"])
    dups = sorted([(c, t) for t, c in tc.items() if c > 1], reverse=True)
    print("dup groups:", len(dups), "pages:", sum(c for c, _ in dups))
    for c, t in dups[:8]:
        print(f"  {c:3}x {t[:90]}")