import json, collections

res = json.load(open("_audit_run/live_meta.json", encoding="utf-8"))
res200 = [r for r in res if r["status"] == 200]

tl = collections.Counter(len(r["title"]) for r in res200)
ml = collections.Counter(len(r["meta"]) for r in res200)
print("title len histogram (deciles):")
buckets = collections.Counter((len(r["title"]) // 10) * 10 for r in res200)
for k in sorted(buckets):
    print(f"  {k:3d}-{k+9:3d}: {buckets[k]:4d}")
print("\nmeta len histogram:")
mb = collections.Counter((len(r["meta"]) // 10) * 10 for r in res200)
for k in sorted(mb):
    print(f"  {k:3d}-{k+9:3d}: {mb[k]:4d}")

print("\n--- sample titles (len, slug) ---")
for r in res200[:8]:
    print(f"  {len(r['title']):3d} | {r['slug']:45s} | {r['title'][:90]}")

print("\n--- sample metas ---")
for r in res200[:6]:
    print(f"  {len(r['meta']):3d} | {r['slug']:40s} | {r['meta'][:100]}")

print("\n--- examples of long metas ---")
longs = [r for r in res200 if len(r["meta"]) > 160][:5]
for r in longs:
    print(f"  {len(r['meta']):3d} | {r['slug']:40s} | {r['meta'][:150]}")