#!/usr/bin/env python3
"""Analyse OK pages: title uniqueness, duplicate groups, meta lengths, schema coverage."""
import json
import re
from collections import Counter, defaultdict

rows = json.load(open("_audit_run/knox_audit_2026-12-05.json", encoding="utf-8"))


def ok(r):
    return not r["soft_404"] and bool(r["meta"]) and bool(r["h1"]) and r["ld_blocks"] > 0 and not r["broken_host"]

ok_rows = [r for r in rows if ok(r)]
print("OK pages:", len(ok_rows), "of", len(rows))

tc = Counter(r["title"] for r in ok_rows)
print("unique titles among OK pages:", len(tc), "of", len(ok_rows))
print("\nlargest duplicate title groups (OK pages):")
for t, n in tc.most_common(10):
    if n > 1:
        pages = [r["page"] for r in ok_rows if r["title"] == t]
        print(f"  {n:>3}x {t[:80]!r}")
        print(f"       e.g. {pages[:3]}")

print("\nmeta length distribution (OK pages):")
ml = sorted(len(r["meta"]) for r in ok_rows)
print("  min", ml[0], "p25", ml[len(ml)//4], "median", ml[len(ml)//2], "max", ml[-1])
print("  under 120 chars:", sum(1 for x in ml if x < 120))
print("  over 160 chars:", sum(1 for x in ml if x > 160))

print("\ntitle length distribution (OK pages):")
tl = sorted(len(r["title"]) for r in ok_rows)
print("  min", tl[0], "median", tl[len(tl)//2], "max", tl[-1])
print("  under 50:", sum(1 for x in tl if x < 50), "over 60:", sum(1 for x in tl if x > 60))

print("\nH1 vs title duplicates (same text):", sum(1 for r in ok_rows if r["h1"] == r["title"]))

print("\nschema types among OK:")
print(Counter(r["ld_types"] for r in ok_rows))

print("\npages with 2+ h1:", sum(1 for r in rows if r["h1_count"] > 1) if "h1_count" in rows[0] else "n/a")

print("\nbroken host but otherwise OK?")
for r in rows:
    if r["broken_host"] and not r["soft_404"] and r["meta"] and r["h1"]:
        print("  ", r["page"], r["broken_host"])