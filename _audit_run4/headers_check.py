import urllib.request, time

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def headers(path):
    url = BASE + path
    for i in range(4):
        try:
            req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                h = {k.lower(): v for k, v in r.headers.items()}
                return r.status, r.geturl(), h
        except Exception as e:
            time.sleep(2 + i)
    return "ERR", url, {}

for p in ["/", "/page01-afford.html", "/page04-hvac-filter.html", "/search.html", "/page98_stairs-stairs-repair-tips.html"]:
    st, final, h = headers(p)
    print(p, "->", st, final)
    for k in ["x-robots-tag", "content-type", "location", "cache-control"]:
        if k in h:
            print("   ", k, "=", h[k][:200])
    print()