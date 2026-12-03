import json, re

rows = json.load(open("content/audit_rows2.json"))

# Verify the malformed meta pattern (name="description" without <meta)
print("=== Malformed meta pattern check ===")
for r in rows:
    if r["http"] == 200 and not r.get("meta_description_raw"):
        # check raw html for the pattern
        pass
# We stored raw only for malformed ones. Let's check a sample via curl.
print("Sampled malformed meta pages (from live):")
for r in sorted(rows, key=lambda x: x["slug"])[:6]:
    print(f"  {r['slug']} -> meta_found={r.get('meta_description_found')} raw={r.get('meta_description_raw','')}")

# Check: pages that are "Article" but ALSO have FAQPage? (double schema)
print("\n=== Pages with multiple JSON-LD types ===")
multi = [r["slug"] for r in rows if len(r["jsonld_types"]) > 1]
print(f"count: {len(multi)}", multi[:10])

# JSON-LD type distribution
from collections import Counter
types = Counter()
for r in rows:
    for t in r["jsonld_types"]:
        types[t] += 1
print("\n=== JSON-LD type distribution ===")
for t, c in types.most_common():
    print(f"  {t}: {c}")

# Check: are there pages where title duplicates a word (e.g., "Home Home Repair")?
print("\n=== Titles with double words ===")
dbl = []
for r in rows:
    t = r.get("title", "")
    words = t.split()
    for i in range(len(words)-1):
        if words[i].lower() == words[i+1].lower():
            dbl.append((r["slug"], t))
            break
print(f"count: {len(dbl)}")
for s, t in dbl[:15]:
    print(f"  {s}: {t}")
