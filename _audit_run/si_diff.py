#!/usr/bin/env python3
"""Exact search-index vs live page coverage."""
import json
import urllib.request

rows = json.load(open("_audit_run/knox_audit_2026-12-05.json", encoding="utf-8"))

# real = not serving the homepage fallback
real = {r["page"] for r in rows if not r["soft_404"]}
fallback = {r["page"] for r in rows if r["soft_404"]}
print("fallback pages:", len(fallback))
print("real pages:", len(real))

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/search-index.json",
                            headers={"User-Agent": "Mozilla/5.0"})
d = json.loads(urllib.request.urlopen(req, timeout=25).read().decode())
pages = d.get("pages", d)
idx = {p["slug"] for p in pages}
print("index entries:", len(idx))

print("\nin index but not a real page:", len(idx - real))
for s in sorted(idx - real):
    print("   ", s, "fallback?" , s in fallback)
print("\nreal pages missing from index:", len(real - idx))
for s in sorted(real - idx):
    print("   ", s)