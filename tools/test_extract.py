#!/usr/bin/env python3
import subprocess
import re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
PAGE = "/page99_repair-service-repair-services.html"

# Fetch page
r = subprocess.run(
    ["curl", "-sL", "--max-time", "10", BASE + PAGE],
    capture_output=True, timeout=15
)
html = r.stdout.decode("utf-8", errors="replace")
print("Fetched:", len(html), "bytes")

# Test extraction
title = ""
h1 = ""
meta_desc = ""
schema = "MISSING"

m = re.search(r'<title>(.*?)</title>', html, re.S)
if m:
    title = m.group(1).strip()
    print("Title:", repr(title))

m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S)
if m:
    h1 = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    print("H1:", repr(h1))

m = re.search(r'<meta name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', html, re.I)
if m:
    meta_desc = m.group(1).strip()
    print("Meta:", repr(meta_desc))

m = re.search(r'<script type=["\']application/ld\+json["\'][^>]*>', html, re.I)
if m:
    schema = "OK"
    print("Schema:", schema)

print("\nSummary:")
print("Title OK:", bool(title))
print("H1 OK:", bool(h1))
print("Meta OK:", bool(meta_desc))
print("Schema OK:", schema)
