import json, os
from collections import Counter

ROOT = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(ROOT, "_audit_current.json"), encoding="utf-8"))
si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p["slug"] for p in si["pages"]}
live = [r for r in d if r["status"] == 200]
si_live = [r for r in live if r["slug"] in si_slugs]
extra = [r for r in live if r["slug"] not in si_slugs]
print("SI pages:", len(si_slugs), "live SI:", len(si_live), "extra live:", len(extra))

print("\n-- extra pages: distinct titles --")
print(Counter(r["title"][:80] for r in extra).most_common(5))
print("extra with real (non-default) title:", [r["slug"] for r in extra if not r["title"].startswith("Knox Demand | Every Homeowner")][:20])
print("extra h1 sample:", Counter(r["h1"][:50] for r in extra).most_common(3))

print("\n-- SI duplicate titles --")
tc = Counter(r["title"] for r in si_live)
dups = {t: n for t, n in tc.items() if n > 1}
print("groups:", len(dups), "pages involved:", sum(dups.values()))
for t, n in sorted(dups.items(), key=lambda x: -x[1])[:15]:
    print(f"  {n:3d}  {t[:95]}")

print("\n-- meta length on SI pages --")
ml = [len(r["meta"]) for r in si_live if r["meta"]]
print("with meta:", len(ml), "of", len(si_live))
print("150-160:", sum(1 for x in ml if 150 <= x <= 160), "<120:", sum(1 for x in ml if x < 120), ">160:", sum(1 for x in ml if x > 160))

print("\n-- missing meta in SI --")
print([r["slug"] for r in si_live if not r["meta"]])

print("\n-- search.html --")
print([ (r['slug'], r['status'], r['h1'], r['ld_types']) for r in live if r['slug']=='search.html'])

print("\n-- schema block types on SI --")
print(Counter(t for r in si_live for t in r["ld_types"]))

print("\n-- sample SI --")
for r in si_live[:2] + si_live[-2:]:
    print(r["slug"], "|", r["title"][:70], "|", r["meta"][:60], "|", r["ld_types"])