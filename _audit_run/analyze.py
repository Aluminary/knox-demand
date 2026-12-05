import json, collections

res = json.load(open("_audit_run/live_meta.json", encoding="utf-8"))
print("total:", len(res))

st = collections.Counter(r["status"] for r in res)
print("\nHTTP status:", dict(st))

bad = [r for r in res if r["status"] != 200]
print("\nNon-200 count:", len(bad))
for r in bad[:20]:
    print("   ", r["status"], r["slug"], r.get("dups"))

short_title = [r for r in res if r["status"] == 200 and not (50 <= len(r["title"]) <= 60)]
print("\nTitle outside 50-60:", len(short_title))
for r in short_title[:15]:
    print(f"   len={len(r['title']):3d}  {r['slug']}")

no_title = [r for r in res if r["status"] == 200 and not r["title"]]
print("\nNo title:", len(no_title))

meta_bad = [r for r in res if r["status"] == 200 and not (150 <= len(r["meta"]) <= 160)]
print("\nMeta outside 150-160:", len(meta_bad))
for r in meta_bad[:15]:
    print(f"   len={len(r['meta']):3d}  {r['slug']}")

print("\nNo meta desc:", len([r for r in res if r["status"] == 200 and not r["meta"]]))
print("\nNo H1:", len([r for r in res if r["status"] == 200 and not r["h1"]]))
for r in [x for x in res if x["status"] == 200 and not x["h1"]][:10]:
    print("   ", r["slug"], "| title:", r["title"][:60])

print("\nSchema types:", collections.Counter(tuple(s[0] for s in r["schemas"]) for r in res if r["status"] == 200).most_common(10))
print("Pages with zero schema:", len([r for r in res if r["status"] == 200 and not r["schemas"]]))
print("Invalid JSON-LD:", len([r for r in res if any(s[0] == "INVALID" for s in r["schemas"])]))
for r in [x for x in res if any(s[0] == "INVALID" for s in x["schemas"])][:10]:
    print("   INVALID:", r["slug"])

print("\nDuplicate meta tags:", len([r for r in res if r["dups"]]))
for r in [x for x in res if x["dups"]][:10]:
    print("   ", r["slug"], r["dups"])