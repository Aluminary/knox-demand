import json, os
from collections import Counter

ROOT = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(ROOT, "_audit_current.json"), encoding="utf-8"))
si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p["slug"] for p in si["pages"]}
live = [r for r in d if r["status"] == 200 and r["slug"] in si_slugs]

print("distinct H1:", len({r["h1"] for r in live}), "of", len(live))
print("distinct title:", len({r["title"] for r in live}))
print("\nHVAC sample:")
for s in ["page23_hvac-furnace-repair.html", "page25_hvac-boiler-repair.html", "page27_hvac-ac-repair.html"]:
    r = next(x for x in live if x["slug"] == s)
    print(" ", s, "|", r["title"][:60], "|", r["h1"][:70])
print("\ncore page01-17 meta lengths:")
for s in [f"page{i:02d}" for i in range(1, 18)]:
    r = next((x for x in live if x["slug"].startswith(s + "-")), None)
    if r:
        print(" ", r["slug"], "meta:", len(r["meta"]) if r["meta"] else "MISSING", "| h1:", r["h1"][:50])