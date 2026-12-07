import json, re, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

HOSTS = [
    "https://5cd66aa1.knox-demand.pages.dev",
    "https://a2d8cfc8.knox-demand.pages.dev",
    "https://e70725fe.knox-demand.pages.dev",
    "https://6a017ec2.knox-demand.pages.dev",
]
PATHS = ["/", "/about.html", "/browse.html", "/page01-afford.html", "/search-index.json", "/robots.txt", "/sitemap.xml"]

def fetch(base, path):
    url = base + path
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
            "Accept": "text/html,application/json,*/*",
        })
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read()
            ct = r.headers.get("content-type", "")
            return url, r.status, len(b), ct, b
    except urllib.error.HTTPError as e:
        return url, e.code, 0, "", b""
    except Exception as e:
        return url, "ERR", 0, "", repr(e).encode()

def check(item):
    base, path = item
    url, status, size, ct, b = fetch(base, path)
    out = {"host": base, "path": path, "status": status, "bytes": size, "ct": ct[:40]}
    if path == "/" and status == 200:
        h = b.decode("utf-8", "ignore")
        t = re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I)
        out["title"] = re.sub(r"\s+", " ", t.group(1)).strip() if t else None
        out["bytes_html"] = len(h)
        if "pages.dev" in h and "page01-afford" in h:
            out["looks_current"] = True
        if "Every Homeowner Question" in h:
            out["looks_old"] = True
    if path == "/search-index.json" and status == 200:
        try:
            d = json.loads(b)
            out["si_pages"] = len(d.get("pages", []))
        except Exception as e:
            out["si_err"] = repr(e)[:80]
    if path in ("/robots.txt", "/sitemap.xml") and status == 200:
        out["body_head"] = b[:200].decode("utf-8", "ignore")
    return out

items = [(b, p) for b in HOSTS for p in PATHS]
with ThreadPoolExecutor(max_workers=12) as ex:
    for r in ex.map(check, items):
        print(json.dumps(r, ensure_ascii=False))
