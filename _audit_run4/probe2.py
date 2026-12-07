import urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"

paths = [
    "/page01-afford.html",
    "/afford.html",
    "/search.html",
    "/about.html",
    "/glossary.html",
    "/page02.html",
    "/_about.html",
    "/page999-nonexistent.html",
    "/does-not-exist-xyz.html",
    "/page01-afford",
]
for p in paths:
    try:
        req = urllib.request.Request(BASE + p, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            b = r.read()
            # identify if it's the homepage shell
            head = b[:2000].decode("utf-8", "replace")
            is_home = "Every Homeowner Question, Answered" in head
            print(p, r.status, len(b), "HOME_HEAD" if is_home else "distinct", r.headers.get("content-type"))
    except Exception as e:
        print(p, "ERR", type(e).__name__, e)