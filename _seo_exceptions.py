#!/usr/bin/env python3
import json, re, collections, os, urllib.request

R = json.load(open("_audit_run4.json", encoding="utf-8"))

print("=== 15 pages missing meta description ===")
for r in R:
    if not r.get("desc"):
        print(f"  {r['slug']:55} title={r.get('title')!r}")

print("\n=== 17 pages with only FAQPage (no Article) ===")
for r in R:
    if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]:
        print(f"  {r['slug']:55} {r.get('title')}")

print("\n=== page with Organization ===")
for r in R:
    if "Organization" in (r["ld_types"] or []):
        print(" ", r["slug"], r.get("title"), r["ld_types"], r["ld_blocks"])

print("\n=== title lengths ===")
tl = [(len(r["title"]), r["slug"], r["title"]) for r in R if r.get("title")]
print("min:", min(tl)[0], "max:", max(tl)[0], "median:", sorted(tl)[len(tl)//2][0])
print("over 60:", sum(1 for x in tl if x[0] > 60))
print("over 70:", sum(1 for x in tl if x[0] > 70))
for x in sorted(tl, reverse=True)[:5]:
    print("  LONG", x)

print("\n=== duplicate titles ===")
tc = collections.Counter(r["title"] for r in R if r.get("title"))
print("dup groups:", sum(1 for k, v in tc.items() if v > 1))
for k, v in tc.most_common(10):
    if v > 1:
        print(f"  {v}x {k[:90]}")

print("\n=== H1 vs title differences ===")
diff = [r for r in R if r.get("h1") and r["title"] and r["h1"][0] != r["title"]]
print(len(diff))
for r in diff[:10]:
    print(" ", r["slug"], "\n    T:", r["title"][:100], "\n    H:", r["h1"][0][:100])

print("\n=== missing canonical ===")
print(sum(1 for r in R if not r.get("canonical")))
print("\n=== meta robots ===")
print(collections.Counter(r.get("meta_robots") for r in R))
