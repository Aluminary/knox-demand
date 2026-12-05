import urllib.request, re, json

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 audit"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read()
            ct = r.headers.get("Content-Type")
            cl = r.headers.get("Content-Length")
            return r.status, ct, cl, b
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type"), e.headers.get("Content-Length"), e.read()

def title(b):
    s = b.decode("utf-8", "replace")
    m = re.search(r"<title[^>]*>(.*?)</title>", s, re.S|re.I)
    return (m.group(1).strip()[:90] if m else "NO TITLE")

for t in ["/", "/nonexistent-page.html", "/_notfound", "/page01-afford.html", "/page100_exterior-exterior-repair-cost.html", "/page500-story-home-journey.html", "/content/page01-afford.html", "/sitemap.xml", "/robots.txt", "/search-index.json"]:
    st, ct, cl, b = get(t)
    print(f"{t:50} {st} {ct} len={len(b)} cl={cl} :: {title(b)[:80]}")