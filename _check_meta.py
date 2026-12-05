import re, urllib.request

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.read().decode("utf-8", "replace")

for slug in ["page01-afford", "page01-afford.html", "page19-bed-bug-bites", "page07-toilet"]:
    s, f, t = get("/" + slug)
    title = re.search(r"<title>(.*?)</title>", t, re.S)
    meta = re.search(r'name="description" content="([^"]*)"', t, re.S)
    print(slug, "| status", s, "| final", f.replace(BASE, ""), "| title", (title.group(1)[:50] if title else None), "| meta", (meta.group(1)[:60] if meta else "NONE"))