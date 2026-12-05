#!/usr/bin/env python3
"""Summarise the audit: exceptions, schema breakdown, title duplication, search-index diff."""
import json
import os
import re
from collections import Counter

D = "_audit_run/knox_audit_2026-12-05.json"
rows = json.load(open(D, encoding="utf-8"))
print("total:", len(rows))

print("\n=== direct http counts ===")
print(Counter(r["http"] for r in rows))
print("\n=== soft-404 (serve homepage) ===")
for r in rows:
    if r["soft_404"]:
        print(f"  {r['page']:<50} http={r['http']:>3} final={r['final_http']}")

print("\n=== missing meta description ===")
for r in rows:
    if not r["meta"]:
        print(f"  {r['page']:<50} soft404={r['soft_404']}")

print("\n=== missing H1 ===")
for r in rows:
    if not r["h1"]:
        print(f"  {r['page']:<50} soft404={r['soft_404']}")

print("\n=== broken absolute host (https://https://) ===")
for r in sorted(rows, key=lambda x: -x["broken_host"]):
    if r["broken_host"]:
        print(f"  {r['page']:<55} count={r['broken_host']:>3}")

print("\n=== schema types ===")
print(Counter(r["schema"] for r in rows))
print("\n=== pages with no schema block ===")
for r in rows:
    if r["ld_blocks"] == 0:
        print("  ", r["page"])

print("\n=== duplicate titles (top) ===")
tc = Counter(r["title"] for r in rows)
print("unique titles:", len(tc), "of", len(rows))
for t, n in tc.most_common(15):
    if n > 1:
        print(f"  {n:>3}x {t[:90]!r}")

print("\n=== canonical ===")
print("with canonical:", sum(1 for r in rows if r["canonical"]))
print("sample og_url:", [r["og_url"][:90] for r in rows if r["og_url"]][:3])

print("\n=== redirect chain ===")
print(Counter(r["chain"] for r in rows))
print("\n=== final_url ext ===")
ext = Counter()
for r in rows:
    u = r["final_url"].split("?")[0]
    ext["html" if u.endswith(".html") else ("root" if u in ("", "/") else "noext")] += 1
print(ext)