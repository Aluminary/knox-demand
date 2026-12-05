import json, os
from collections import defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(ROOT, "_audit_current.json"), encoding="utf-8"))
si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p["slug"] for p in si["pages"]}
live = {r["slug"]: r for r in d if r["status"] == 200 and r["slug"] in si_slugs}

groups = defaultdict(list)
for s, r in live.items():
    groups[r["title"]].append(s)

print("-- largest duplicate-title groups --")
for t, slugs in sorted(groups.items(), key=lambda x: -len(x[1]))[:12]:
    print(f"\n{len(slugs)}x {t[:100]}")
    for s in slugs[:6]:
        print("   ", s, "|", live[s]["h1"][:70])
    if len(slugs) > 6:
        print("    ...")

print("\n-- unique titles --", len(groups), "pages:", len(live))
print("\n-- pages whose title != h1 --", sum(1 for r in live.values() if r["title"].rstrip("| Knox Demand").strip() != r["h1"]))
for s, r in list(live.items()):
    if r["title"].rstrip("| Knox Demand").strip() != r["h1"]:
        print("  ", s, "|", r["title"][:70], "||", r["h1"][:70])
        break