#!/usr/bin/env python3
import json, re, urllib.request, collections

P = json.load(open("_audit_prod.json", encoding="utf-8"))
print("PROD total:", len(P))
print("missing H1:", sum(1 for r in P if r["h1_count"] == 0))
print("with H1:", sum(1 for r in P if r["h1_count"] > 0))
print("missing meta:", sum(1 for r in P if not r.get("desc")))
print("FAQ-only:", sum(1 for r in P if r["ld_blocks"] == 1 and r["ld_types"] == ["FAQPage"]))
print("no canonical:", sum(1 for r in P if not r.get("canonical")))
print("noindex:", sum(1 for r in P if r.get("robots") == "noindex"))
broken = [r for r in P if r.get("title") and re.match(r"^\d+\s", r["title"])]
print("broken numeric titles:", len(broken))
for r in broken[:5]:
    print("  ", r["slug"], "|", r["title"])
print("pages with H1:")
for r in P:
    if r["h1_count"]:
        print("  ", r["slug"], "|", r["title"], "| h1:", r["h1"][0][:80])

print("\n=== 5cd66aa1 /search headers ===")
req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/search", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=20) as r:
    print("status", r.status, "x-robots-tag", r.headers.get("x-robots-tag"), "ctype", r.headers.get("content-type"))
req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/", headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=20) as r:
    print("home status", r.status, "x-robots-tag", r.headers.get("x-robots-tag"))
