#!/usr/bin/env python3
"""Show homepage broken-URL contexts."""
import re
import urllib.request

req = urllib.request.Request("https://5cd66aa1.knox-demand.pages.dev/", headers={"User-Agent": "Mozilla/5.0"})
h = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
for m in re.finditer(r"https://https://", h):
    s = max(0, m.start() - 90)
    print("..." + h[s:m.start() + 120].replace("\n", " ")[:240])
    print("---")