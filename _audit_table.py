import json, os
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(ROOT, "_audit_current.json"), encoding="utf-8"))
si = json.load(open(os.path.join(ROOT, "search-index.json"), encoding="utf-8"))
si_slugs = {p["slug"] for p in si["pages"]}
live = {r["slug"]: r for r in d if r["status"] == 200 and r["slug"] in si_slugs}

print("### MISSING META")
for s, r in live.items():
    if not r["meta"]:
        print(f"| {s} | {r['status']} | {r['title']} | {r['h1']} | MISSING | {'/'.join(r['ld_types'])} | FAIL |")

print("\n### SEARCH.HTML")
r = next(x for x in d if x["slug"] == "search.html")
print(f"| {r['slug']} | {r['status']} | {r['title']} | (none) | OK (72) | {'/'.join(r['ld_types'])} | FAIL - no H1, not in SI |")

print("\n### DUP GROUPS")
g = defaultdict(list)
for s, r in live.items():
    g[r["title"]].append(s)
for t, slugs in sorted(g.items(), key=lambda x: -len(x[1]))[:10]:
    print(f"{len(slugs)}\t{t}\t{slugs[0]} ... {slugs[-1]}")