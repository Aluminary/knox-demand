import json
from collections import Counter

rows = json.load(open("content/audit_rows2.json"))

print("=== FINAL AUDIT SUMMARY ===")
print(f"Total pages audited: {len(rows)}")
print(f"HTTP 200: {sum(1 for r in rows if r['http']==200)} of {len(rows)}")

# Titles < 50 chars
short_title = [r for r in rows if r["title"] and len(r["title"]) < 50]
print(f"Titles < 50 chars: {len(short_title)}")
for r in sorted(short_title, key=lambda x: len(x['title'])):
    print(f"  {r['slug']} | len={len(r['title'])} | {r['title'][:55]!r}")

# Meta desc < 100 chars
short_meta = [r for r in rows if r.get("meta_description") and len(r["meta_description"]) < 100]
print(f"\nMeta desc < 100 chars: {len(short_meta)}")
for r in sorted(short_meta, key=lambda x: len(x['meta_description'])):
    print(f"  {r['slug']} | len={len(r['meta_description'])} | {r['meta_description'][:80]!r}")

# Schema types
types = Counter()
for r in rows:
    for t in r["jsonld_types"]:
        types[t] += 1
print(f"\nJSON-LD types: {dict(types)}")

# H1 check
h1_ok = sum(1 for r in rows if r.get("h1"))
print(f"H1 present: {h1_ok}/{len(rows)}")

# Keyword map: verify title contains target keyword
print("\n=== Keyword coverage (first 10 sample titles) ===")
for r in sorted(rows, key=lambda x: x["slug"])[:10]:
    print(f"  {r['slug']} | {r['title'][:60]!r}")
