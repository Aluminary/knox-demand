import csv, json, os, re
from collections import Counter

rows = list(csv.DictReader(open("_audit_1204.csv", encoding="utf-8")))
print("rows:", len(rows))
real = [r for r in rows if r["fallback"] != "True"]
fallback = [r for r in rows if r["fallback"] == "True"]
print("real pages:", len(real), "fallbacks:", len(fallback))
print("fallback list:", [r["path"] for r in fallback])

idx = json.load(open("search-index.json"))["pages"]
idx_slugs = {p["slug"] for p in idx}
real_slugs = {r["path"] for r in real}
print("index entries:", len(idx_slugs))
print("real not in index:", sorted(real_slugs - idx_slugs)[:20], "count", len(real_slugs - idx_slugs))
print("index not real:", sorted(idx_slugs - real_slugs)[:20], "count", len(idx_slugs - real_slugs))

print("\n-- desc missing --")
for r in real:
    if r["desc_len"] == "0" or len(r["desc"]) < 40:
        print(r["path"], "len=", r["desc_len"], repr(r["desc"][:60]))

print("\n-- title length stats --")
tl = [int(r["title_len"]) for r in real]
print("min", min(tl), "max", max(tl), "avg", round(sum(tl)/len(tl),1))
print("over 60:", sum(1 for x in tl if x > 60), "over 70:", sum(1 for x in tl if x > 70))
dl = [int(r["desc_len"]) for r in real]
print("desc min", min(dl), "max", max(dl), "avg", round(sum(dl)/len(dl),1))
print("desc over 160:", sum(1 for x in dl if x > 160), "under 120:", sum(1 for x in dl if x < 120))

print("\n-- schema types --")
c = Counter()
for r in real:
    for t in json.loads(r["types"].replace("'", '"')) if r["types"] else []:
        c[t] += 1
print(c.most_common(20))

print("\n-- jsonld blocks per page --")
print(Counter(int(r["jsonld"]) for r in real))
print("invalid jsonld:", sum(1 for r in real if int(r["jsonld_valid"]) == 0))
print("jsonld blocks but 0 valid:", [(r["path"], r["jsonld"]) for r in real if int(r["jsonld"]) > 0 and int(r["jsonld_valid"]) == 0][:10])