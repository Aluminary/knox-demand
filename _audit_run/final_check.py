#!/usr/bin/env python3
"""Confirm live homepage asset/link breakage and final search-index facts."""
import json
import re
import urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
req = urllib.request.Request(BASE + "/", headers={"User-Agent": "Mozilla/5.0"})
h = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
print("home len:", len(h))
print("broken host count:", h.count("https://https://"))
print("canonical tag:", "canonical" in h.lower())
print("sitemap link:", re.findall(r'<link[^>]+rel=["\']sitemap["\'][^>]*>', h)[:1])
print("stylesheet:", re.findall(r"<link[^>]+stylesheet[^>]*>", h)[:1])
print("robots meta:", re.findall(r'<meta[^>]+name=["\']robots["\'][^>]*>', h)[:1])

req2 = urllib.request.Request(BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
d = json.loads(urllib.request.urlopen(req2, timeout=25).read().decode())
pages = d.get("pages", d)
print("\nindex entries:", len(pages))
print("empty descriptions:", sum(1 for p in pages if not (p.get("description") or "").strip()))
print("has search.html:", any(p.get("slug") == "search.html" for p in pages))
print("has about.html:", any(p.get("slug") == "about.html" for p in pages))
print("has index.html:", any(p.get("slug") == "index.html" for p in pages))
print("unique slugs:", len({p.get("slug") for p in pages}))