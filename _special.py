import urllib.request, re, json

BASE = "https://5cd66aa1.knox-demand.pages.dev"
paths = ["/sitemap.xml", "/robots.txt", "/home.html", "/home", "/live_home.html", "/probe_live.html", "/site-deployment.html", "/about", "/glossary", "/search.html", "/feed.xml", "/manifest.json"]

def clean(s):
    if not s: return ""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()

for p in paths:
    try:
        req = urllib.request.Request(BASE + p, headers={"User-Agent": "Mozilla/5.0 SEO-Audit/1.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read(300000)
            ct = r.headers.get("content-type", "")
            t = re.search(r"<title[^>]*>(.*?)</title>", body.decode("utf-8", "replace"), re.S | re.I)
            print(f"{p:28} {r.getcode()} {len(body):7} {ct[:40]:40} | {clean(t.group(1))[:80] if t else 'NO TITLE'}")
    except Exception as e:
        print(f"{p:28} ERR {str(e)[:100]}")
