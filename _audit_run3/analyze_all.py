import json, re, os
from collections import Counter

allr = json.load(open("_audit_run3/results.json")) + json.load(open("_audit_run3/results_extra.json"))
print("combined:", len(allr))
print("status:", Counter(r["status"] for r in allr))
print("no title:", sum(1 for r in allr if not r["title"]))
print("no meta:", [r["slug"] for r in allr if not r["meta"]])
print("no h1:", [r["slug"] for r in allr if not r["h1"]])
print("no og:", sum(1 for r in allr if not r["og"]))
print("no canonical:", sum(1 for r in allr if not r["canonical"]))
print("ld blocks:", Counter(r["ld_blocks"] for r in allr))
print("ld errors:", sum(r["ld_errors"] for r in allr))
print("ld types:", Counter(t for r in allr for t in r["ld_types"]))
print("ld0:", [r["slug"] for r in allr if r["ld_blocks"] == 0][:20])

tc = Counter((r["title"] or "").strip().lower() for r in allr)
dups = {t: c for t, c in tc.items() if c > 1}
print("duplicate title groups:", len(dups), "pages involved:", sum(dups.values()))
for t, c in list(dups.items())[:15]:
    print("  DUP", c, "|", t)

ml = [len(r["meta"]) for r in allr if r["meta"]]
tl = [len(r["title"]) for r in allr if r["title"]]
print("meta len min/avg/max:", min(ml), round(sum(ml)/len(ml),1), max(ml))
print("title len min/avg/max:", min(tl), round(sum(tl)/len(tl),1), max(tl))
print("meta 140-165:", sum(1 for x in ml if 140 <= x <= 165), "of", len(ml))
print("title 45-65:", sum(1 for x in tl if 45 <= x <= 65), "of", len(tl))

# missing h1 details
for r in allr:
    if not r["h1"]:
        print("NOH1:", r["slug"], r["title"])

# slug uniqueness
slugs = [r["slug"] for r in allr]
print("duplicate slugs:", [s for s, c in Counter(slugs).items() if c > 1])

# local files not fetched
files = {f for f in os.listdir(".") if f.endswith(".html")}
fetched = set(slugs)
print("local not audited:", len(files - fetched))
print("audited not local:", len(fetched - files))