import json, collections, hashlib, re

res = json.load(open("_audit_seo2_full.json"))
titles = collections.defaultdict(list)
h1s = collections.defaultdict(list)
metas = collections.defaultdict(list)
md5s = collections.Counter()
for r in res:
    titles[r["title"]].append(r["slug"])
    h1s[r["h1"]].append(r["slug"])
    metas[r["meta"]].append(r["slug"])
    md5s[r.get("md5")] += 1

print("duplicate titles:", sum(1 for v in titles.values() if len(v) > 1), "groups")
for t, v in sorted(titles.items(), key=lambda x: -len(x[1]))[:10]:
    print(" ", len(v), repr(t[:60]), v[:5])

print("\nduplicate H1s:", sum(1 for v in h1s.values() if len(v) > 1))
print("duplicate metas:", sum(1 for v in metas.values() if len(v) > 1))
print("duplicate body md5 (exact):", sum(1 for v in md5s.values() if v > 1), "groups")

# canonical tags
canon = 0
for r in res:
    pass
print("\ntotal pages:", len(res))
print("unique titles:", len(titles), "unique h1:", len(h1s), "unique meta:", len([m for m in metas if m[0]]))