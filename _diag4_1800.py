import os, re, hashlib, requests

BASE = "https://5cd66aa1.knox-demand.pages.dev"
UA = {"User-Agent": "Mozilla/5.0 Chrome/126.0 Safari/537.36"}

def norm(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()

def live(path):
    r = requests.get(BASE + path, headers=UA, timeout=30)
    return r.status_code, r.text

samples = ["/", "/index.html", "/about", "/about.html", "/glossary", "/glossary.html",
           "/privacy", "/search", "/page01-afford", "/page01-afford.html",
           "/page19-bed-bug-bites", "/page19-bed-bug-bites.html", "/hvac-filter",
           "/leaky-faucet"]

print("path | live_len | live_title | local_content_match | local_root_match")
for p in samples:
    st, h = live(p)
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    title = re.sub(r"\s+", " ", t.group(1)).strip()[:60] if t else "NO TITLE"
    # local candidates
    cands = [f"content{p}" if not p.startswith("/") or p == "/" else "content" + p,
             "content" + p + ".html" if p.endswith(".html") else "content" + p + ".html"]
    matches = []
    for c in cands:
        if c.startswith("//"):
            c = c[1:]
        if os.path.exists(c):
            lh = open(c, encoding="utf-8", errors="ignore").read()
            if norm(lh) == norm(h):
                matches.append(c)
    print(f"{p:<34} {len(h):>6} | {title:<58} | {matches if matches else 'no match'}")