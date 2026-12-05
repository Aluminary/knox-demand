#!/usr/bin/env python3
"""Inspect live JSON-LD host usage and homepage schema."""
import json
import re
import urllib.error
import urllib.request
from collections import Counter

BASE = "https://5cd66aa1.knox-demand.pages.dev"


class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


op = urllib.request.build_opener(NR)


def get(path):
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0"})
        with op.open(req, timeout=25) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return "ERR", str(e)


st, home = get("/")
print("home:", st, "len:", len(home))

blocks = re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
                    home, re.S | re.I)
print("home ld blocks:", len(blocks))
for b in blocks:
    try:
        o = json.loads(b.strip())
        print("  type:", o.get("@type"), "| url:", str(o.get("url"))[:120], "| @id:", str(o.get("@id"))[:120])
    except Exception as e:
        print("  BAD JSON", e)

print("\n=== hosts found across live pages ===")
hosts = Counter()
for slug in ["page01-afford", "page04-hvac-filter", "page21-mattress", "page250_computer-computer-repairs", "search"]:
    st, b = get("/" + slug)
    for m in re.finditer(r"https://([a-z0-9]+\.knox-demand\.pages\.dev)", b):
        hosts[m.group(1)] += 1
print(hosts.most_common(10))

print("\n=== broken double-https count on sample pages ===")
for slug in ["page01-afford", "page04-hvac-filter", "page21-mattress"]:
    st, b = get("/" + slug)
    print(slug, "double-https:", b.count("https://https://"), "len:", len(b))

print("\n=== meta missing: check page04 (has meta) vs page01 ===")
for slug in ["page01-afford", "page02-preapproval", "page04-hvac-filter", "page08-electrical"]:
    st, b = get("/" + slug)
    d = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\'](.*?)["\']', b, re.S | re.I)
    print(slug, "meta:", "YES" if d else "NO", "| h1:", len(re.findall(r"<h1", b, re.I)))