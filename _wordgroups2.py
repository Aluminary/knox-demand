import csv, json, os, re
from collections import Counter, defaultdict

wc = list(csv.DictReader(open("_audit_work/wordcounts.csv", encoding="utf-8")))

def pnum(s):
    m = re.match(r"page(\d+)[-_]", s)
    return int(m.group(1)) if m else 0

print("longest pages:")
for r in sorted(wc, key=lambda x: -int(x["words"]))[:12]:
    print(f"  {int(r['words']):4d}  {r['slug']}")

print("\ncore pages (hyphen) word counts:")
core = [r for r in wc if re.match(r"page\d+-", r["slug"])]
print("count:", len(core))
for r in sorted(core, key=lambda x: pnum(x["slug"])):
    print(f"  {int(r['words']):4d}  {r['slug']}")

idx = json.load(open("search-index.json", encoding="utf-8"))["pages"]
idx_slugs = {p["slug"] for p in idx}
root = {f for f in os.listdir(".") if f.endswith(".html") and not f.startswith("_live")}
print("\nindex:", len(idx_slugs), "root:", len(root))
print("root not in index:", len(root - idx_slugs))
print("index not in root:", len(idx_slugs - root))
print("\nroot not in index, by type:")
print(" hyphen core:", len([s for s in root - idx_slugs if re.match(r"page\d+-", s)]))
print(" underscore gen:", len([s for s in root - idx_slugs if re.match(r"page\d+_", s)]))
print(" other:", sorted([s for s in root - idx_slugs if not re.match(r"page\d+[-_]", s)]))
print("\nroot-only hyphen sample:", sorted([s for s in root - idx_slugs if re.match(r"page\d+-", s)])[:30])
