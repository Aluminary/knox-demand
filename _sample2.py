import urllib.request, re, json, os, hashlib

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def fetch(path):
    url = BASE + path
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 SEO-Audit/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.getcode(), r.read(800000)
    except Exception as e:
        return None, str(e).encode()

def clean(s):
    if not s: return ""
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def summary(path):
    code, body = fetch(path)
    if code is None:
        return {"path": path, "error": body[:120].decode("utf-8", "replace")}
    html = body.decode("utf-8", "replace")
    t = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S | re.I)
    return {"path": path, "status": code, "bytes": len(html), "title": clean(t.group(1))[:80] if t else None, "h1": clean(h1.group(1))[:80] if h1 else None}

paths = ["/", "/index.html", "/about.html", "/glossary.html", "/search", "/search.html",
         "/page01-afford", "/page02-preapproval", "/page03-leaky-faucet", "/page04-hvac-filter",
         "/page05-unclog-sink", "/page06-electrical", "/page07-toilet", "/page08-electrical",
         "/page09-hvac-system", "/page10-roof-gut", "/page11-lawn", "/page12-pests",
         "/page13-safety", "/page14-paint", "/page15-checklist", "/page96_home-repair-home-repair-tips",
         "/page99_repair-service-repair-services", "/page100_exterior-exterior-repair-cost",
         "/page113_foundation-foundation-repair", "/page200_", "/page300_", "/page338_"]
for p in paths:
    print(json.dumps(summary(p), ensure_ascii=False))
