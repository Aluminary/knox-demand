#!/usr/bin/env python3
import json
import re
import urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"


def get(path, timeout=30):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 SEOAudit"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


st, site = get("/sitemap.xml")
print("sitemap:", st, len(site))
print("first 1500 bytes:")
print(site[:1500].decode("utf-8", "replace"))