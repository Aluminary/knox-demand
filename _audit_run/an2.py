#!/usr/bin/env python3
import json
import os
import re
from collections import Counter

D = "_audit_run/final_5cd66aa1.json"
rows = json.load(open(D, encoding="utf-8"))
print("pages:", len(rows))

print("\n=== direct 200 (no redirect) ===")
for r in rows:
    if r["direct_status"] == "200":
        print(f"  {r['page']:<60} final={r['final_status']} fb={r['is_fallback']}")

print("\n=== soft-404 (serves homepage fallback) ===")
for r in rows:
    if r["is_fallback"]:
        print(f"  {r['page']:<60} direct={r['direct_status']} final={r['final_status']}")

print("\n=== redirect count by chain ===")
print(Counter(r["chain"] for r in rows).most_common(10))

print("\n=== final_url extension split ===")
ext = Counter()
for r in rows:
    u = r["final_url"].split("?")[0]
    ext["html" if u.endswith(".html") else ("root" if u in ("", "/") else "noext")] += 1
print(ext)

print("\n=== final_url not matching page ===")
for r in rows:
    if r["final_url"].lstrip("/") != r["page"] and r["final_url"].lstrip("/") != r["page"].replace(".html", ""):
        print(f"  {r['page']:<55} -> {r['final_url']}")

print("\n=== missing meta ===")
for r in rows:
    if not r["meta"]:
        print(f"  {r['page']:<60} fb={r['is_fallback']}")

print("\n=== missing h1 ===")
for r in rows:
    if not r["h1"]:
        print(f"  {r['page']:<60} fb={r['is_fallback']} title={r['title'][:60]!r}")

print("\n=== no ld / ld bad ===")
for r in rows:
    if not r["ld_types"] or r["ld_bad"]:
        print(f"  {r['page']:<55} types={r['ld_types']!r} bad={r['ld_bad']}")

print("\n=== duplicate titles ===")
tc = Counter(r["title"] for r in rows)
for t, n in tc.most_common(12):
    if n > 1:
        print(f"  {n:>3}x {t[:95]!r}")
print("unique titles:", len(tc), "of", len(rows))