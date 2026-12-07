import os, re, requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

def norm(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()

def live(path):
    r = requests.get(BASE + path, headers=UA, timeout=30)
    return r.status_code, r.text

def local_variants(p):
    if p == "/":
        names = ["content/index.html", "index.html"]
    elif p.endswith(".html"):
        names = ["content" + p, p]
    else:
        names = ["content" + p + ".html", p + ".html", "content" + p + "/index.html"]
    return [n for n in names if os.path.isfile(n)]

samples = ["/", "/index.html", "/about", "/about.html", "/glossary", "/glossary.html",
           "/privacy", "/search", "/page01-afford", "/page01-afford.html",
           "/page19-bed-bug-bites", "/page19-bed-bug-bites.html", "/hvac-filter",
           "/leaky-faucet"]

print("path | live_len | live_title | local_match")
for p in samples:
    st, h = live(p)
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    title = re.sub(r"\s+", " ", t.group(1)).strip()[:60] if t else "NO TITLE"
    matches = []
    for c in local_variants(p):
        if norm(open(c, encoding="utf-8", errors="ignore").read()) == norm(h):
            matches.append(c)
    print(f"{p:<34} {len(h):>6} | {title:<58} | {matches if matches else 'no local match'}")