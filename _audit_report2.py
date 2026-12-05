import re, os, csv, json
from collections import Counter

rows = list(csv.DictReader(open("_audit_work/full_audit.csv", encoding="utf-8")))
ok = [r for r in rows if r["Status"] == "OK"]

print("=== unique titles (693 live pages) ===")
print("unique:", len({r["Title"] for r in ok}), "of", len(ok))
tc = Counter(r["Title"] for r in ok)
print("\ntop duplicate title groups:")
for t, c in tc.most_common(12):
    print(f"{c:4d}  {t[:90]}")

print("\n=== schema type counts ===")
alltypes = Counter()
for r in ok:
    for t in filter(None, r["Schema"].split(",")):
        alltypes[t] += 1
print(alltypes.most_common(20))

print("\n=== OK pages WITHOUT BreadcrumbList ===")
nb = [r["Page"] for r in ok if "BreadcrumbList" not in r["Schema"]]
print(len(nb), nb[:10])

print("\n=== OK pages WITHOUT Article ===")
na = [r["Page"] for r in ok if "Article" not in r["Schema"] and "FAQPage" not in r["Schema"]]
print(len(na), na[:10])

print("\n=== 15 no-meta pages: local file meta check ===")
for r in ok:
    if not r["Meta"] and r["Page"].endswith(".html"):
        p = r["Page"]
        if os.path.exists(p):
            raw = open(p, encoding="utf-8", errors="ignore").read(4000)
            has = 'name="description"' in raw
            broken = bool(re.search(r'<meta[^>]*name="description"', raw))
            print(f"{p:45s} local_has_desc={has} local_tag_ok={broken}")
        else:
            print(p, "local missing")
