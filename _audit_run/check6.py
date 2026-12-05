#!/usr/bin/env python3
"""Head check on a live content page + broken URL context."""
import re
import urllib.error
import urllib.request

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


st, b = get("/page21-mattress")
print("status", st, "len", len(b))
# show the broken URL context
for m in re.finditer(r"https://https://", b):
    s = max(0, m.start() - 120)
    print("...", b[s:m.start() + 160].replace("\n", " ")[:300])
    print("---")
    if m.start() > 20000:
        break

print("\n=== head of page21 (first 1800 chars) ===")
print(b[:1800])