import json, re, os
from collections import Counter

ROOT = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(ROOT, "_audit_current.json"), encoding="utf-8"))
print("total audited:", len(d))
print("status counts:", Counter(r["status"] for r in d))
live = [r for r in d if r["status"] == 200]

print("\n-- missing meta (200) --")
for r in live:
    if not r["meta"]:
        print(" ", r["slug"], "|", r["title"][:70])

print("\n-- no h1 --")
for r in live:
    if not r["h1"]:
        print(" ", r["slug"], "|", r["title"][:70])

print("\n-- title length > 65 --")
long_t = [r for r in live if len(r["title"]) > 65]
print(len(long_t), [(r["slug"], len(r["title"])) for r in long_t[:15]])

print("\n-- meta length stats --")
ml = [len(r["meta"]) for r in live if r["meta"]]
print("count", len(ml), "min", min(ml), "max", max(ml), "avg", round(sum(ml)/len(ml)))
print("under 120:", sum(1 for x in ml if x < 120), "over 170:", sum(1 for x in ml if x > 170))

print("\n-- jsonld types --")
c = Counter(t for r in live for t in r["ld_types"])
print(c.most_common(20))

print("\n-- ld block count dist --")
print(Counter(r["ld_blocks"] for r in live))

print("\n-- og:title present --", sum(1 for r in live if r["og"]), "/", len(live))

# doubled url bug scan
print("\n-- doubled https:// in page (fetch needed) --")
# titles duplicates
tc = Counter(r["title"] for r in live if r["title"])
dups = {t: n for t, n in tc.items() if n > 1}
print("duplicate titles:", len(dups))
for t, n in list(dups.items())[:10]:
    print("  ", n, t[:90])

# SI vs local
si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p["slug"] for p in si["pages"]}
local = {f for f in os.listdir(ROOT) if f.lower().endswith(".html")}
print("\nSI pages:", len(si_slugs), "local html:", len(local), "union audited:", len(d))
extra = local - si_slugs
print("local not in SI:", len(extra))
print("not starting with _ :", sorted(x for x in extra if not x.startswith("_"))[:40])
print("SI not local:", sorted(si_slugs - local)[:10])
print("SI not live:", sorted(si_slugs - {r['slug'] for r in live})[:10])