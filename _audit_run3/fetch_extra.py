import json, os, re, sys
sys.path.insert(0, "_audit_run3")
from audit_fetch import fetch, BASE

d = json.load(open("/tmp/si.json"))
si = {p["slug"] for p in d["pages"]}
files = {f for f in os.listdir(".") if f.endswith(".html")}
extra = sorted(files - si)
print("extra local pages:", len(extra))

# dedupe and fetch
results = []
for slug in extra:
    r = fetch(slug)
    results.append(r)
    if r["status"] != 200:
        print("NON200", slug, r["status"], r.get("error"))

json.dump(results, open("_audit_run3/results_extra.json", "w"), indent=1)
print("fetched", len(results), "non200", sum(1 for r in results if r["status"] != 200))
print("no title", sum(1 for r in results if not r["title"]))
print("no meta", sum(1 for r in results if not r["meta"]))
print("no h1", sum(1 for r in results if not r["h1"]))
print("ld0", sum(1 for r in results if r["ld_blocks"] == 0))