import urllib.request, urllib.parse, json, time

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def probe(path, follow=True):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 audit"})
    try:
        r = urllib.request.urlopen(req, timeout=20)
        body = r.read(3000)
        return r.status, r.headers.get("Location"), r.headers.get("Content-Type"), len(body)
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Location"), e.headers.get("Content-Type"), 0
    except Exception as e:
        return "ERR", str(e)[:60], None, 0

tests = [
 "/", "/page01-afford.html", "/page01-afford/", "/page08-electrical.html",
 "/page100_exterior-exterior-repair-cost.html", "/page500-story-home-journey.html",
 "/content/page01-afford.html", "/content/page08-electrical.html",
 "/about.html", "/glossary.html", "/search.html", "/search",
 "/sitemap.xml", "/robots.txt", "/search-index.json",
 "/page200_fix-fix-repair.html", "/page300_flooring-repair-guide.html",
 "/_notfound", "/nonexistent-page.html",
]
for t in tests:
    print(f"{t:52} {probe(t)}")
print("---- content sample hashes ----")
print(probe("/content/page01-afford.html")[0])