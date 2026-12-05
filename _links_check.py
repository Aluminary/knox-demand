import csv, json, os, re
from collections import Counter

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
fallbacks = {r["path"] for r in rows if r["fallback"] == "True"}
real = [r["path"] for r in rows if r["fallback"] != "True"]
print("fallbacks:", len(fallbacks))

# schema per page
schema_pages = Counter()
for r in rows:
    if r["fallback"] == "True":
        continue
    types = []
    if r["types"]:
        try:
            types = json.loads(r["types"].replace("'", '"'))
        except Exception:
            types = []
    key = "+".join(types) if types else "NONE"
    schema_pages[key] += 1
print("schema type sets:", schema_pages.most_common(10))

# links from real pages -> fallback targets
linked_fallback = Counter()
link_re = re.compile(r'href=["\']([^"#]+?)["\']', re.I)
for p in real:
    if not os.path.exists(p):
        continue
    html = open(p, encoding="utf-8", errors="ignore").read()
    for m in link_re.findall(html):
        u = m.split("?")[0].split("#")[0]
        if not u or u.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        target = u
        if not target.endswith(".html"):
            target = target + ".html" if os.path.exists(target + ".html") else target
        if target in fallbacks:
            linked_fallback[target] += 1
print("fallback pages linked from real pages:", len(linked_fallback), "total links:", sum(linked_fallback.values()))
print(linked_fallback.most_common(15))

# how many real pages link to anything at all
print("real pages:", len(real))