import csv, json, os, re

ROOT = r"C:/Users/Nathans first comput/knox"
path = os.path.join(ROOT, "_audit_5cd66aa1_20261206.csv")
rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
print("rows:", len(rows))
print("\nstatus counts:")
from collections import Counter
print(Counter(r["status"] for r in rows).most_common(10))

def has(r, needle):
    return needle.lower() in (r["status"] or "").lower()

print("\nmalformed JSON-LD:", sum(1 for r in rows if has(r, "malformed JSON-LD")))
print("no meta:", sum(1 for r in rows if has(r, "no meta description")))
print("soft 404:", sum(1 for r in rows if has(r, "soft 404")))
print("no H1:", sum(1 for r in rows if has(r, "no H1")))
print("title >60:", sum(1 for r in rows if has(r, ">60")))
print("title differs:", sum(1 for r in rows if has(r, "differs from search-index")))

print("\nPAGES WITH MALFORMED JSON-LD:")
for r in rows:
    if has(r, "malformed JSON-LD"):
        print(f"  {r['path']:<50} {r['http']} ld={r['ld_valid']}/{int(r['ld_valid'])+int(r['ld_bad'])} types={r['schema'][:60]}")

print("\nPAGES WITH NO META:")
for r in rows:
    if has(r, "no meta description"):
        print(f"  {r['path']:<50} ld={r['schema']}")

print("\nSOFT 404:")
for r in rows:
    if has(r, "soft 404"):
        print(f"  {r['path']:<50} {r['title'][:80]!r}")

print("\nPAGE19 rows:")
for r in rows:
    if "page19" in r["path"]:
        print(r["path"], "|", r["title"], "| status:", r["status"])

print("\nPAGE20:")
for r in rows:
    if r["path"] == "/page20-toddler-bed":
        print(r["title"], len(r["title"]), "|", r["status"])

print("\nSchema validity summary:")
print("  all ld_valid>=1:", all(int(r["ld_valid"]) >= 1 for r in rows))
print("  any ld_bad>0:", sum(1 for r in rows if int(r["ld_bad"]) > 0))
print("  ld types top:", Counter(t for r in rows for t in [r["schema"].split("; ", 1)[-1]] if t and "/" not in t).most_common(10))

print("\nSearch index vs local:")
try:
    import urllib.request
    req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
    si = json.load(urllib.request.urlopen(req, timeout=30))
    pages = si.get("pages", si)
    for p in pages:
        if p["slug"] in ("page19-bed-bug-bites.html", "page20-toddler-bed.html"):
            print("SI", p["slug"], "->", repr(p.get("title")))
except Exception as e:
    print("SI read error", e)