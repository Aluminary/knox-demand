import urllib.request, re, json

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def get(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 audit"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read()
            return r.status, r.geturl(), b
    except urllib.error.HTTPError as e:
        return e.code, e.geturl(), e.read()

def info(b):
    s = b.decode("utf-8", "replace")
    t = re.search(r"<title[^>]*>(.*?)</title>", s, re.S|re.I)
    return (t.group(1).strip()[:100] if t else "NO TITLE"), len(s)

for p in ["/page01-afford.html", "/page01-afford/", "/page02-preapproval.html", "/page08-electrical.html", "/page50-fireplace-fireplace-repair-services.html", "/page100_exterior-exterior-repair-cost.html", "/about.html", "/glossary.html", "/nonexistent-xyz.html", "/search.html", "/index.html"]:
    st, fin, b = get(p)
    ti, ln = info(b)
    print(f"{p:52} {st} -> {fin.replace(BASE,''):40} {ln:6} :: {ti}")