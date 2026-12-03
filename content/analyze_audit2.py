import json

rows = json.load(open("content/audit_rows.json"))

print("=== 15 PAGES MISSING meta description ===")
for r in rows:
    if r["http"] == 200 and not r["meta_description"]:
        print(f"{r['slug']} | title={r['title'][:50]!r} | h1={r['h1'][:40]!r} | jsonld={r['jsonld_present']} | url={r['slug']}")

print("\n=== SCHEMA QUALITY CHECKS ===")
bad_jsonld = []
for r in rows:
    if r["jsonld_present"] > 0 and not r["jsonld_types"]:
        bad_jsonld.append(r["slug"])
print("pages with jsonld but no parsed types:", len(bad_jsonld), bad_jsonld[:5])

# show jsonld_types for a few sample pages
for slug in ["index.html", "page01-afford.html", "page03-leaky-faucet.html", "page100_appliances-appliance-repairs-near-me.html", "page19-bed-bug-bites.html"]:
    r = next(x for x in rows if x["slug"] == slug)
    print(f"\n--- {slug} ---")
    print(f"  http={r['http']} title={r['title'][:60]!r} h1={r['h1'][:50]!r}")
    print(f"  meta_desc_len={len(r['meta_description'])}")
    print(f"  jsonld_types={r['jsonld_types']}")
    print(f"  body_h1={r['body_h1']}")
