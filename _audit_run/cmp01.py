#!/usr/bin/env python3
"""Compare local page01 with live extensionless vs live .html target; get fallback signature."""
import hashlib
import re
import urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"


def get(url, follow=True):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.read().decode("utf-8", "replace"), r.geturl()
    except Exception as e:
        return "ERR", str(e), ""


local = open("content/page01-afford.html", encoding="utf-8", errors="replace").read()


def title(h):
    m = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


print("local title:", title(local))
print("local sha:", hashlib.sha256(local.encode()).hexdigest()[:16])

st, h, fin = get(BASE + "/page01-afford.html")
print("\nlive .html (followed):", st, "final:", fin, "sha:", hashlib.sha256(h.encode()).hexdigest()[:16])
print("live title:", title(h))
print("same as local:", h == local)

st2, h2, fin2 = get(BASE + "/page01-afford")
print("\nlive noext:", st2, "final:", fin2, "sha:", hashlib.sha256(h2.encode()).hexdigest()[:16])
print("live noext title:", title(h2))

st3, fb, _ = get(BASE + "/does-not-exist.html")
print("\nfallback sha:", hashlib.sha256(fb.encode()).hexdigest()[:16], "len:", len(fb))
print("page700 is fallback:", fb and get(BASE + "/page700.html")[1] == fb)