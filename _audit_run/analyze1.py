#!/usr/bin/env python3
import json
import os
import re
from collections import Counter

D = "_audit_run/audit_5cd66aa1_2026-12-05.json"
data = json.load(open(D, encoding="utf-8"))
print("pages:", len(data))

# byte-size distribution / possible fallback pages
sizes = Counter()
for r in data:
    sizes[r.get("bytes", 0)] += 1
print("\ntop sizes:")
for b, n in sizes.most_common(8):
    print(f"  {b:>7}  {n}")

print("\nsmall pages (< 4000 bytes):")
for r in sorted(data, key=lambda x: x.get("bytes", 0))[:25]:
    print(f"  {r['slug']:<55} {r.get('status')} {r.get('bytes'):>7}  {r.get('title','')[:60]!r}")

print("\n--- missing meta ---")
for r in data:
    if not r.get("meta"):
        print(f"  {r['slug']:<55} status={r.get('status')} bytes={r.get('bytes')}")

print("\n--- missing h1 ---")
for r in data:
    if not r.get("h1"):
        print(f"  {r['slug']:<55} status={r.get('status')}")

print("\n--- ld issues ---")
for r in data:
    if r.get("ld_blocks") == 0 or r.get("ld_bad", 0) > 0 or r.get("ld_types") == "":
        print(f"  {r['slug']:<55} blocks={r.get('ld_blocks')} valid={r.get('ld_valid')} bad={r.get('ld_bad')} types={r.get('ld_types')}")

print("\n--- schema types ---")
print(Counter(r.get("ld_types", "") for r in data).most_common(10))

print("\n--- canonical host values ---")
hosts = Counter()
for r in data:
    c = r.get("canonical") or ""
    m = re.search(r"https?://([^/]+)", c)
    hosts[m.group(1) if m else (c or "NONE")] += 1
for h, n in hosts.most_common(10):
    print(f"  {n:>4}  {h}")

print("\n--- robots ---")
print(Counter(r.get("robots", "") for r in data).most_common(5))

print("\n--- title length stats ---")
tl = sorted((len(r.get("title", "")), r["slug"]) for r in data)
print("min:", tl[:5])
print("max:", tl[-5:])
ml = sorted((len(r.get("meta", "")), r["slug"]) for r in data)
print("meta min:", ml[:5])
print("meta max:", ml[-3:])

print("\n--- duplicate titles ---")
tc = Counter(r.get("title", "") for r in data)
for t, n in tc.most_common(5):
    if n > 1:
        print(f"  {n}x {t[:90]!r}")