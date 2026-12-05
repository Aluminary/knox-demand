import urllib.request, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def head(p, n=1800):
    req = urllib.request.Request(BASE + "/" + p, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        s = r.read().decode("utf-8", "replace")
    return s[:n]

for p in ["page05-unclog-sink.html", "page23_hvac-furnace-repair.html", "page232_DIY-diys-near-me.html"]:
    s = head(p)
    print("=====", p)
    for line in s.splitlines()[:16]:
        if any(k in line for k in ["<title", "description", "canonical", "og:url", "og:title", "<h1"]):
            print(repr(line[:240]))