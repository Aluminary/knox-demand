import json, re, os, html
from collections import Counter

res = json.load(open("_audit_run3/results.json"))
print("total checked:", len(res))
print("status counts:", Counter(r["status"] for r in res))

def norm(s):
    return (s or "").strip().lower()

no_title = [r for r in res if not r["title"] or not r["title"].strip()]
no_meta = [r for r in res if not r["meta"] or len(r["meta"].strip()) < 20]
no_h1 = [r for r in res if not r["h1"]]
no_og = [r for r in res if not r.get("og")]
no_canon = [r for r in res if not r.get("canonical")]
print("missing title:", len(no_title))
print("missing meta (<20 chars):", len(no_meta))
print("missing h1:", len(no_h1))
print("missing og:", len(no_og))
print("missing canonical:", len(no_canon))
print("ld_blocks distribution:", Counter(r["ld_blocks"] for r in res))
print("ld_errors:", sum(r["ld_errors"] for r in res))
print("empty ld_types:", sum(1 for r in res if r["ld_blocks"] and not r["ld_types"]))

print("\nstatus/content-type odd:")
for r in res:
    if r["status"] != 200 or "text/html" not in (r.get("ctype") or ""):
        print(r["slug"], r["status"], r.get("ctype"), r.get("error"))

print("\nshort/missing titles (first 30):")
for r in no_title[:30]:
    print(" ", r["slug"], repr(r["title"]))

print("\nmissing h1 (first 30):")
for r in no_h1[:30]:
    print(" ", r["slug"], "|", r["title"])

print("\nmissing meta (first 20):")
for r in no_meta[:20]:
    print(" ", r["slug"], "|", r["meta"][:80] if r["meta"] else None)

print("\nld types:", Counter(t for r in res for t in r["ld_types"]))
print("\nld_errors pages:", [r["slug"] for r in res if r["ld_errors"]][:20])
print("\nld_blocks==0 pages:", [r["slug"] for r in res if r["ld_blocks"] == 0][:30])

# duplicates
tc = Counter(norm(r["title"]) for r in res)
print("\nduplicate titles:", [t for t, c in tc.items() if c > 1][:20])

# meta length stats
ml = [len(r["meta"]) for r in res if r["meta"]]
tl = [len(r["title"]) for r in res if r["title"]]
print("\nmeta len min/avg/max:", min(ml), round(sum(ml)/len(ml),1), max(ml))
print("title len min/avg/max:", min(tl), round(sum(tl)/len(tl),1), max(tl))
print("meta 140-165:", sum(1 for x in ml if 140 <= x <= 165), "of", len(ml))
print("title 45-65:", sum(1 for x in tl if 45 <= x <= 65), "of", len(tl))