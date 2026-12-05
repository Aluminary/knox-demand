import json, os, re, urllib.request
from bs4 import BeautifulSoup

BASE = "https://5cd66aa1.knox-demand.pages.dev"
os.chdir(r"C:/Users/Nathans first comput/knox")

def fetch(u):
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; SEO Audit/1.0)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as e:
        return None, f"ERR {type(e).__name__}: {e}"

def summ(html):
    s = BeautifulSoup(html, "html.parser")
    t = s.title.get_text(strip=True) if s.title else ""
    m = s.find("meta", attrs={"name": re.compile("^description$", re.I)})
    meta = (m.get("content") or "").strip() if m else ""
    h1 = [h.get_text(" ", strip=True) for h in s.find_all("h1")]
    return t, meta, h1

for slug in ["about.html", "browse.html", "glossary.html", "page08-electrical.html",
             "page500-story-home-journey.html", "page501-story-home-fixes-planting.html", "search.html"]:
    st, html = fetch(BASE + "/" + slug)
    if html.startswith("ERR"):
        print(slug, "->", html)
        continue
    t, m, h1 = summ(html)
    print(f"\n{slug} http={st} bytes={len(html)}")
    print("  title:", t[:110])
    print("  meta len:", len(m), "H1s:", len(h1), h1[:1])

print("\n=== local content checks ===")
for f in ["content/page01-afford.html", "content/page08-electrical.html", "content/about.html",
          "content/search.html", "content/page500-story-home-journey.html", "content/page501-story-home-fixes-planting.html"]:
    if not os.path.exists(f):
        print(f, "MISSING")
        continue
    h = open(f, encoding="utf-8", errors="replace").read()
    s = BeautifulSoup(h, "html.parser")
    m = s.find("meta", attrs={"name": re.compile("^description$", re.I)})
    meta = (m.get("content") or "").strip() if m else ""
    t = s.title.get_text(strip=True) if s.title else ""
    h1 = [x.get_text(" ", strip=True) for x in s.find_all("h1")]
    print(f, "| title len", len(t), "| meta len", len(meta), "| H1", len(h1))
