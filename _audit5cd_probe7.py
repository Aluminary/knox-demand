import hashlib, os, re, urllib.request
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
os.chdir(r"C:/Users/Nathans first comput/knox")

def fetch(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read()
            return r.status, r.geturl(), body
    except Exception as e:
        return None, None, str(e).encode()

def summ(body):
    s = BeautifulSoup(body.decode("utf-8", "replace"), "html.parser")
    t = s.title.get_text(strip=True) if s.title else ""
    m = s.find("meta", attrs={"name": re.compile("^description$", re.I)})
    meta = (m.get("content") or "").strip() if m else ""
    h1 = [h.get_text(" ", strip=True) for h in s.find_all("h1")]
    return t, meta, h1

paths = ["/", "/index", "/about", "/browse", "/glossary", "/page08-electrical",
         "/page500-story-home-journey", "/page501-story-home-fixes-planting", "/search.html"]
for p in paths:
    st, final, body = fetch(p)
    if isinstance(body, str):
        print(p, "ERR", body)
        continue
    t, m, h1 = summ(body)
    print(f"{p:<45} http={st} final={final} bytes={len(body)} md5={hashlib.md5(body).hexdigest()[:8]} title={t[:60]!r} meta={len(m)} h1={len(h1)}")

print("\n=== file mtimes ===")
for f in ["content/page01-afford.html", "content/page04-hvac-filter.html", "content/page08-electrical.html",
          "content/about.html", "content/search.html", "search-index.json"]:
    print(f, os.path.getmtime(f))

print("\n=== sitemap/robots ===")
for p in ["/sitemap.xml", "/robots.txt"]:
    req = urllib.request.Request(BASE + p, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read(500)
            print(p, r.status, r.headers.get("content-type"), repr(body[:300]))
    except Exception as e:
        print(p, "ERR", e)
