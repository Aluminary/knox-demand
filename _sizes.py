import json, collections

res = json.load(open("_audit_seo2_full.json"))
sizes = collections.Counter()
for r in res:
    b = r.get("bytes", 0)
    if b < 4000:
        sizes["<4KB"] += 1
    elif b < 6000:
        sizes["4-6KB"] += 1
    else:
        sizes[">6KB"] += 1
print("size buckets:", sizes)

titles = collections.defaultdict(list)
for r in res:
    titles[r["title"]].append(r["slug"])
unique_titles = [t for t, v in titles.items() if len(v) == 1]
print("\nunique titles:", len(unique_titles))
for t in unique_titles[:30]:
    print("  ", repr(t[:70]), titles[t][0])

print("\nsmallest 10 pages:")
for r in sorted(res, key=lambda x: x.get("bytes", 0))[:10]:
    print(" ", r["bytes"], r["slug"], "|", r["title"][:50])

print("\nlargest 5:")
for r in sorted(res, key=lambda x: -x.get("bytes", 0))[:5]:
    print(" ", r["bytes"], r["slug"], "|", r["title"][:50])