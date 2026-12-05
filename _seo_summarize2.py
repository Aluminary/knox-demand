#!/usr/bin/env python3
import json, collections, sys

path = sys.argv[1] if len(sys.argv) > 1 else "_audit_prod.json"
R = json.load(open(path, encoding="utf-8"))
print("FILE:", path, "total:", len(R))
print("status:", collections.Counter(r["status"] for r in R))
print("robots header:", collections.Counter(r.get("robots") for r in R))
print("missing title:", sum(1 for r in R if not r.get("title")))
print("missing H1:", sum(1 for r in R if r["h1_count"] == 0))
print("multi H1:", sum(1 for r in R if r["h1_count"] > 1))
print("missing meta:", sum(1 for r in R if not r.get("desc")))
lens = [len(r["desc"]) for r in R if r.get("desc")]
print("meta present:", len(lens), "min/median/max:", (min(lens), sorted(lens)[len(lens)//2], max(lens)) if lens else None)
print("meta <120:", sum(1 for x in lens if x < 120))
print("no schema:", sum(1 for r in R if r["ld_blocks"] == 0))
print("schema parse errors:", sum(1 for r in R if r["ld_bad"] > 0))
print("types:", collections.Counter(t for r in R for t in (r["ld_types"] or [])))
print("FAQ-only:", sum(1 for r in R if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]))
print("no canonical:", sum(1 for r in R if not r.get("canonical")))
tc = collections.Counter(r["title"] for r in R if r.get("title"))
print("dup title groups:", sum(1 for k, v in tc.items() if v > 1), "pages in dups:", sum(v for k, v in tc.items() if v > 1))
print("top dup:", tc.most_common(5))
print("\nBroken titles (start with number + space):")
for r in R:
    if r.get("title") and r["title"][:2].strip().rstrip(".").isdigit() and len(r["title"]) < 40:
        print(" ", r["slug"], "|", r["title"])
print("\nSample first 10:")
for r in R[:10]:
    print(f"  {r['slug'][:45]:47} {r['status']} title={r.get('title')!r} h1={r['h1_count']} meta={len(r.get('desc') or '')} ld={r['ld_types']}")
