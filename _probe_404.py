import urllib.request, urllib.error, hashlib, re

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"

def fetch(path):
    url = BASE + path
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        body = r.read()
        return r.status, dict(r.headers), body
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()

for p in ["/", "/nonexistent-xyz-123.html", "/page18-plumbing.html", "/about.html",
          "/search.html", "/glossary.html", "/page08-electrical.html",
          "/page01-afford.html", "/page999-does-not-exist.html"]:
    st, h, b = fetch(p)
    txt = b.decode("utf-8", "replace")
    m = re.search(r"<title>(.*?)</title>", txt, re.S | re.I)
    title = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
    print(f"{p} | {st} | len={len(b)} | sha={hashlib.md5(b).hexdigest()[:8]} | title={title[:70]!r}")
    print("   ct:", h.get("content-type"), "| server:", h.get("server"), "| cf-cache:", h.get("cf-cache-status"))