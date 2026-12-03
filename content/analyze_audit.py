import json

rows = json.load(open("content/audit_rows.json"))

print("=== HTTP Status distribution ===")
from collections import Counter
print(Counter(r["http"] for r in rows))

print("\n=== Pages missing metadata (200 then check) ===")
missing = []
for r in rows:
    if r["http"] != 200:
        missing.append((r["slug"], "HTTP", r["http"]))
        continue
    issues = []
    if not r["title"]: issues.append("title")
    if not r["meta_description"]: issues.append("meta_description")
    if not r["h1"]: issues.append("h1")
    if r["jsonld_present"] == 0: issues.append("jsonld")
    if issues:
        missing.append((r["slug"], ",".join(issues), ""))
print("count:", len(missing))
for m in missing:
    print(m)

print("\n=== Title length stats ===")
lens = [len(r["title"]) for r in rows if r["title"]]
print("min", min(lens), "max", max(lens), "avg", sum(lens)/len(lens))

print("\n=== Meta desc length stats ===")
md = [len(r["meta_description"]) for r in rows if r["meta_description"]]
print("min", min(md), "max", max(md), "avg", sum(md)/len(md))

print("\n=== H1 count ===")
h1count = sum(1 for r in rows if r["h1"])
print("pages with h1:", h1count, "of", len(rows))

print("\n=== JSON-LD types ===")
from collections import Counter
types = Counter()
for r in rows:
    for t in r["jsonld_types"]:
        types[t] += 1
print(types)
